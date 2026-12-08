import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pytest
from pydantic import ValidationError
from schema import StudentProfile


def test_valid_profile_is_accepted():
    profile = StudentProfile(
        name="Fayaaz",
        age=18,
        course="Computer Science",
        skills=["Python", "Java", "SQL"],
        is_student=True,
    )
    assert profile.age == 18
    assert isinstance(profile.skills, list)


def test_invalid_age_is_rejected():
    with pytest.raises(ValidationError):
        StudentProfile(
            name="Fayaaz",
            age=150,
            course="Computer Science",
            skills=["Python"],
            is_student=True,
        )


def test_unexpected_field_is_rejected():
    with pytest.raises(ValidationError):
        StudentProfile(
            name="Fayaaz",
            age=18,
            course="Computer Science",
            skills=["Python"],
            is_student=True,
            extra_field="not allowed",
        )


def test_wrong_type_is_rejected():
    with pytest.raises(ValidationError):
        StudentProfile(
            name="Fayaaz",
            age="eighteen",
            course="Computer Science",
            skills=["Python"],
            is_student=True,
        )
