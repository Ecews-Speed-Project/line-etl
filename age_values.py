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

AGE_BAND_COLUMNS=('AgeBand_AtStart','AgeBand')
def age_band(value):
    if value is None or isinstance(value,bool):return None
    try:
        age=Decimal(str(value).strip())
        if not age.is_finite() or age<0:return None
        if age<1:return 'Lessthan1'
        if age<5:return '1-4yrs'
        if age>=65:return '65+yrs'
        start=int(age//5)*5
        return f'{start}-{start+4}yrs'
    except (InvalidOperation,ValueError,TypeError):return None

def apply_age_bands(record):
    keys={''.join(c for c in str(key).casefold() if c.isalnum()):key for key in record}
    if not any(key in keys for key in ('ageatstartofart','currentage','agebandatstart','ageband')):return record
    record['AgeBand_AtStart']=age_band(record.get(keys.get('ageatstartofart')))
    record['AgeBand']=age_band(record.get(keys.get('currentage')))
    return record
