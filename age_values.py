"""Apply the requested infant month bands to age at ART start in exported linelists."""
from decimal import Decimal,InvalidOperation

def apply_start_age(record):
    keys={''.join(c for c in str(key).casefold() if c.isalnum()):key for key in record}
    months_key=keys.get('ageinmonths');age_key=keys.get('ageatstartofart')
    if months_key is None or age_key is None:return record
    raw=record[months_key]
    if raw is None or isinstance(raw,bool):return record
    try:
        months=Decimal(str(raw).strip())
        if months.is_finite() and 0<=months<=59 and months==months.to_integral_value():
            record[age_key]=int(months)//12
    except (InvalidOperation,ValueError,TypeError):pass
    return record
