"""
pages/home_page.py
------------------
Page Object Model for the Become Hero AI Fitness web app.
https://celebrated-wisp-6f676c.netlify.app

Groups all locators and user-flow actions into one reusable class.
Tests import this class instead of repeating locator logic everywhere.

Key discovery during test development:
  The tier selection, BMI calculator, and workout plan sections are
  only rendered AFTER the user clicks "Start Training →". Tests that
  need those sections must call click_start_training() first.
"""

from playwright.sync_api import Page, expect


class HomePage:

    URL = "https://celebrated-wisp-6f676c.netlify.app"

    def __init__(self, page: Page):
        self.page = page

        # ── Hero section ───────────────────────────────────────────
        self.hero_heading = page.get_by_role(
            "heading", name="Train Smarter"
        )
        # The nav "Start Training" button (always visible)
        self.nav_start_button = page.get_by_role("button", name="Start Training")
        # The hero CTA arrow button (always visible)
        self.hero_start_button = page.get_by_role("button", name="Start Training →")

        # ── Tier selection (visible only after clicking Start Training) ──
        self.heading_choose_level = page.get_by_role(
            "heading", name="Choose Your Level"
        )
        self.beginner_heading = page.get_by_role("heading", name="Beginner")
        self.intermediate_heading = page.get_by_role("heading", name="Intermediate")
        self.advanced_heading = page.get_by_role("heading", name="Advanced")

        # ── BMI calculator (visible only after clicking Start Training) ──
        self.height_input = page.get_by_role("spinbutton", name="Height (cm)").first
        self.weight_input = page.get_by_role("spinbutton", name="Weight (kg)").first
        self.calculate_button = page.get_by_role("button", name="Calculate BMI & Generate Plan").first
        
        self.male_button   = page.locator("[data-gender='male']").first
        self.female_button = page.locator("[data-gender='female']").first
        self.other_button  = page.locator("[data-gender='other']").first

        # ── Workout plan / set tracker ─────────────────────────────
        self.mission_status_heading = page.get_by_role(
            "heading", name="Mission Status"
        )
        self.progress_bar = page.locator("text=0%")
        self.set_checkboxes = page.locator('input[type="checkbox"]')

        # ── Ask Master chatbot ─────────────────────────────────────
        self.ask_master_heading = page.get_by_role("heading", name="Ask Master", exact=True)
        self.chat_input = page.get_by_role("textbox", name="Ask about workouts, nutrition")
        
        self.ask_master_button = page.get_by_role("button", name="Ask Master")

        # ── FAQ ────────────────────────────────────────────────────
        self.faq_heading = page.get_by_role(
            "heading", name="Frequently Asked Questions"
        )
        self.faq_who     = page.get_by_text("Who is this app for?")
        self.faq_beginner = page.get_by_text("Can absolute beginners use this?")
        self.faq_equipment = page.get_by_text("Do I need gym equipment?")
        self.faq_how_often = page.get_by_text("How often should I follow the plan?")

    # ── Actions ────────────────────────────────────────────────────

    def goto(self):
        """Navigate to the Become Hero home page."""
        self.page.goto(self.URL)

    def click_start_training(self):
        """
        Click the hero 'Start Training →' CTA.

        IMPORTANT: The tier selection, BMI calculator, and workout plan
        sections are only rendered after this button is clicked.
        Always call this before interacting with those sections.
        """
        self.hero_start_button.click()
        self.page.wait_for_timeout(1500)

    def select_tier(self, level: str):
        """
        Click a training tier card.
        level: 'Beginner' | 'Intermediate' | 'Advanced'
        """
        self.page.get_by_role("heading", name=level).click()

    def fill_bmi_form(self, gender: str, height_cm: str, weight_kg: str):
        gender_map = {
        "Male":   self.male_button,
        "Female": self.female_button,
        "Other":  self.other_button,
        }
        gender_map[gender].click()
        self.page.wait_for_timeout(500)
        self.height_input.fill(height_cm)
        self.weight_input.fill(weight_kg)
        self.calculate_button.click()

    def check_set(self, index: int):
        """Check off a workout set by its 0-based index."""
        self.set_checkboxes.nth(index).check()

    def ask_master(self, question: str):
        """Send a question to the Ask Master AI chatbot."""
        self.chat_input.fill(question)
        self.ask_master_button.click()
    def open_faq(self, faq_locator):
        """Expand a FAQ accordion item by passing its locator."""
        faq_locator.click()
