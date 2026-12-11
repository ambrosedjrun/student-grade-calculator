# tests/test_grades.py — Student Grade Calculator Tests

import pytest
from grades_6_12 import (
    calculate_letter_grade,
    calculate_average,
    calculate_gpa,
    get_student_summary,
    is_passing,
)


# ── calculate_letter_grade ─────────────────────────────────────────────────

def test_calculate_letter_grade_A() -> None:
    """A score of 95 returns the letter grade A."""
    assert calculate_letter_grade(95) == "A"

def test_calculate_letter_grade_B() -> None:
    """A score of 85 returns the letter grade B."""
    assert calculate_letter_grade(85) == "B"

def test_calculate_letter_grade_F() -> None:
    """A score of 50 returns the letter grade F."""
    assert calculate_letter_grade(50) == "F"

def test_calculate_letter_grade_boundary_exactly_90() -> None:
    """A score of exactly 90 returns the letter grade A."""
    assert calculate_letter_grade(90) == "A"

def test_calculate_letter_grade_invalid_above_100() -> None:
    """A score above 100 raises ValueError."""
    with pytest.raises(ValueError):
        calculate_letter_grade(110)

def test_calculate_letter_grade_invalid_negative() -> None:
    """A negative score raises ValueError."""
    with pytest.raises(ValueError):
        calculate_letter_grade(-5)


# ── is_passing ─────────────────────────────────────────────────────────────

def test_is_passing_high_score_returns_true() -> None:
    """A score of 85 is passing."""
    assert is_passing(85) is True

def test_is_passing_boundary_exactly_60_returns_true() -> None:
    """A score of exactly 60 is passing."""
    assert is_passing(60) is True

def test_is_passing_just_below_60_returns_false() -> None:
    """A score of 59.9 is not passing."""
    assert is_passing(59.9) is False

def test_is_passing_zero_returns_false() -> None:
    """A score of 0 is not passing."""
    assert is_passing(0) is False

def test_is_passing_invalid_above_100_raises() -> None:
    """A score above 100 raises ValueError."""
    with pytest.raises(ValueError):
        is_passing(110)


# ── calculate_average ──────────────────────────────────────────────────────

def test_calculate_average_returns_correct_value() -> None:
    """The average of 80, 90 and 70 is 80.0."""
    assert calculate_average([80, 90, 70]) == 80.0

def test_calculate_average_single_score() -> None:
    """The average of a single score is that score."""
    assert calculate_average([100]) == 100.0

def test_calculate_average_empty_list_raises() -> None:
    """An empty list raises ValueError."""
    with pytest.raises(ValueError):
        calculate_average([])


# ── calculate_gpa ──────────────────────────────────────────────────────────

def test_calculate_gpa_all_A() -> None:
    """All A grades give a GPA of 4.0."""
    assert calculate_gpa(["A", "A", "A"]) == 4.0

def test_calculate_gpa_mixed_grades() -> None:
    """A, B and C grades give a GPA of 3.0."""
    assert calculate_gpa(["A", "B", "C"]) == 3.0

def test_calculate_gpa_empty_list_raises() -> None:
    """An empty list raises ValueError."""
    with pytest.raises(ValueError):
        calculate_gpa([])

def test_calculate_gpa_invalid_grade_raises() -> None:
    """An unknown letter grade raises ValueError."""
    with pytest.raises(ValueError):
        calculate_gpa(["A", "X", "B"])


# ── get_student_summary ────────────────────────────────────────────────────

def test_get_student_summary_contains_name() -> None:
    """The summary includes the student's name."""
    result = get_student_summary("Alice", [90, 85, 92])
    assert "Alice" in result

def test_get_student_summary_blank_name_raises() -> None:
    """A blank name raises ValueError."""
    with pytest.raises(ValueError):
        get_student_summary("  ", [90, 85])

def test_get_student_summary_empty_scores_raises() -> None:
    """An empty scores list raises ValueError."""
    with pytest.raises(ValueError):
        get_student_summary("Bob", [])
