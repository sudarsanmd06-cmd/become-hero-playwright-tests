"""
tests/test_regression.py
------------------------
REGRESSION SUITE — Become Hero AI Fitness App

Covers the core user journeys end to end:
  1. Tier selection — Beginner, Intermediate, Advanced
  2. BMI form submission → workout plan generation
  3. BMI form validation (empty submission)
  4. Workout set tracking and progress bar update
  5. Ask Master chatbot — sends a question and gets a response
  6. FAQ accordion — items expand and reveal answers

These are the main happy-path scenarios that would typically be
executed manually each release cycle. Automating them here covers
the highest-risk regression cases first.
"""

import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage


# ── Helper: navigate and click Start Training ──────────────────────────────

def go_and_start(page: Page) -> HomePage:
    """Navigate to the app and click Start Training → to reveal all sections."""
    home = HomePage(page)
    home.goto()
    home.click_start_training()
    return home


# ── 1. Tier selection ──────────────────────────────────────────────────────

@pytest.mark.parametrize("level", ["Beginner", "Intermediate", "Advanced"])
def test_tier_selection(page: Page, level: str):
    """
    Clicking each training tier heading should keep it visible
    (selected state) — verifying the click is registered and
    the UI responds without errors.
    """
    home = go_and_start(page)

    home.select_tier(level)

    # After clicking, the heading should still be visible
    expect(page.get_by_role("heading", name=level)).to_be_visible()


# ── 2. BMI form → plan generation ─────────────────────────────────────────

def test_bmi_form_generates_workout_plan(page: Page):
    home = go_and_start(page)

    home.select_tier("Beginner")
    home.fill_bmi_form("Male", "175", "70")
    page.wait_for_timeout(1000)

    # After BMI calculation, click Unlock to generate the workout plan
    page.get_by_role("button", name="Unlock").click()
    page.wait_for_timeout(1000)

    expect(home.mission_status_heading).to_be_visible(timeout=15000)


# ── 3. BMI form validation ─────────────────────────────────────────────────

def test_bmi_form_requires_inputs_before_generating_plan(page: Page):
    home = go_and_start(page)
    home.select_tier("Beginner")
    page.wait_for_timeout(500)

    home.calculate_button.click()
    expect(home.mission_status_heading).not_to_be_visible()


# ── 4. Set tracking / progress bar ────────────────────────────────────────

def test_checking_set_updates_progress(page: Page):
    home = go_and_start(page)

    home.select_tier("Beginner")
    home.fill_bmi_form("Male", "175", "70")
    page.wait_for_timeout(1000)

    page.get_by_role("button", name="Unlock").click()
    page.wait_for_timeout(1000)

    expect(home.mission_status_heading).to_be_visible(timeout=15000)
    expect(page.get_by_text("0%")).to_be_visible()

    # Checkboxes are styled — click the label next to the first checkbox
    page.locator("label.set-label").first.click()

    expect(page.get_by_text("0%")).not_to_be_visible()

# ── 5. Ask Master chatbot ──────────────────────────────────────────────────

def test_ask_master_responds_to_fitness_question(page: Page):
    home = go_and_start(page)

    home.select_tier("Beginner")
    home.fill_bmi_form("Male", "175", "70")
    page.wait_for_timeout(1000)
    page.get_by_role("button", name="Unlock").click()
    page.wait_for_timeout(2000)

    # Scroll to chatbot using exact heading
    page.get_by_role("heading", name="Ask Master", exact=True).scroll_into_view_if_needed()
    page.wait_for_timeout(1000)

    chat_input = page.get_by_role("textbox", name="Ask about workouts, nutrition").first
    expect(chat_input).to_be_visible(timeout=10000)
    chat_input.fill("What should I eat before a workout?")
    page.get_by_role("button", name="Ask Master").first.click()

    expect(page.get_by_text("Champion").first).to_be_visible(timeout=20000)


# ── 6. FAQ accordion ──────────────────────────────────────────────────────

def test_faq_equipment_question_expands(page: Page):
    home = HomePage(page)
    home.goto()

    home.open_faq(home.faq_equipment)
    page.wait_for_timeout(500)

    # Check the specific answer text is visible
    expect(page.get_by_text("Most exercises are gym-based")).to_be_visible()


