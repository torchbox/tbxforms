"""
Tests to verify BaseWagtailFormBuilder.
"""

from types import SimpleNamespace

from django import forms

import pytest

from crispy_forms.utils import render_crispy_form

from tbxforms.fields import DateInputField

# Only the tox environments with a "wt" factor install Wagtail
wagtail_forms = pytest.importorskip("wagtail.contrib.forms.forms")

from tbxforms.forms import (  # noqa: E402
    BaseWagtailFormBuilder,
    TbxFormsMixin,
)


class WagtailFormBuilder(BaseWagtailFormBuilder):
    """The form builder set up as the README describes."""

    def get_form_class(self):
        return type(
            "WagtailForm",
            (TbxFormsMixin, wagtail_forms.BaseForm),
            self.formfields,
        )


def make_field(field_type, **attrs):
    """Stand in for a Wagtail form field, so no database is needed."""
    return SimpleNamespace(
        **{
            "field_type": field_type,
            "clean_name": field_type,
            "label": field_type.title(),
            "help_text": "",
            "required": True,
            "default_value": "",
            "choices": "",
            **attrs,
        }
    )


def test_date_field_uses_date_input_field():
    formfields = WagtailFormBuilder([make_field("date")]).formfields
    assert isinstance(formfields["date"], DateInputField)


# Editors can separate choices with commas or put one on each line
@pytest.mark.parametrize("choices", ["Red, Green", "Red\r\nGreen"])
def test_multiselect_field_uses_checkboxes(choices):
    builder = WagtailFormBuilder([make_field("multiselect", choices=choices)])
    field = builder.formfields["multiselect"]
    assert isinstance(field.widget, forms.CheckboxSelectMultiple)
    assert list(field.choices) == [("Red", "Red"), ("Green", "Green")]


def test_form_renders():
    builder = WagtailFormBuilder(
        [
            make_field("singleline"),
            make_field("date"),
            make_field("multiselect", choices="Red, Green"),
        ]
    )
    html = render_crispy_form(builder.get_form_class()())
    assert 'class="tbxforms"' in html
    assert 'name="date_0"' in html
    assert 'type="checkbox"' in html
