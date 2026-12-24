import re

from django import template

register = template.Library()

SPECIAL_LABELS = {'AImachineLearning': 'AI & Machine Learning'}


@register.filter
def skill_label(name):
    """Turn a skill key such as 'DatabaseFundamentals' into 'Database Fundamentals'."""
    return SPECIAL_LABELS.get(name) or re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', str(name))
