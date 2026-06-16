"""
tests/test_smoke.py
-------------------
SMOKE SUITE — Become Hero AI Fitness App

Quick, high-level checks that the core sections of the app load
and are in a usable state. Run these before the full regression
suite as a fast "is the build broken?" gate.

Tests:
  1. Page loads with correct title and hero section
  2. All three training tiers are visible (after clicking Start Training)
  3. BMI calculator section is present (after clicking Start Training)
  4. Ask Master chatbot section is present (after clicking Start Training)
"""

import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage


# ── Test 1: Basic page load ────────────────────────────────────────────────

def test_page_loads_with_correct_title_and_hero(page: Page):
    """
    Verify the page loads, has the right title, and the hero
    heading and Start Training button are immediately visible
    without any user interaction.
    """
    home = HomePage(page)
    home.goto()

    expect(page).to_have_title("Become Hero 🏋️ | Train Smarter. Build Strength.")
    expect(home.hero_heading).to_be_visible()
    expect(home.hero_start_button).to_be_visible()


# ── Test 2: Training tiers ─────────────────────────────────────────────────

def test_all_three_training_tiers_visible(page: Page):
    """
    After clicking 'Start Training →', verify all three training
    tier headings (Beginner, Intermediate, Advanced) are visible.

    Note: These sections are conditionally rendered — they do not
    exist in the DOM until the Start Training CTA is clicked.
    """
    home = HomePage(page)
    home.goto()
    home.click_start_training()

    expect(home.beginner_heading).to_be_visible()
    expect(home.intermediate_heading).to_be_visible()
    expect(home.advanced_heading).to_be_visible()


# ── Test 3: BMI calculator ─────────────────────────────────────────────────

def test_bmi_calculator_section_is_present(page: Page):
    home = HomePage(page)
    home.goto()
    home.click_start_training()

    # BMI section only appears after selecting a tier
    home.select_tier("Beginner")
    page.wait_for_timeout(1000)

    expect(page.get_by_role("heading", name="Analyze Your Stats")).to_be_visible()


# ── Test 4: Ask Master chatbot ─────────────────────────────────────────────

def test_ask_master_chatbot_section_is_present(page: Page):
    home = HomePage(page)
    home.goto()
    home.click_start_training()

    # Ask Master only appears after selecting tier + unlocking plan
    home.select_tier("Beginner")
    home.fill_bmi_form("Male", "175", "70")
    page.wait_for_timeout(1000)
    page.get_by_role("button", name="Unlock").click()
    page.wait_for_timeout(1000)

    expect(home.ask_master_heading).to_be_visible()