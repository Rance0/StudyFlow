from app.schemas.booking import BookingCreate
import pytest
from pydantic import ValidationError

def test_create_booking():
    booking = BookingCreate(slot_id=1)
    assert booking.slot_id == 1

@pytest.mark.parametrize('num', [0, -1])
def test_invalid_slot_id(num):
    with pytest.raises(ValidationError) as exc_info:
        BookingCreate(slot_id=num)

    errors = exc_info.value.errors()

    assert len(errors) == 1
    assert errors[0]['type'] == 'greater_than'
    assert errors[0]['loc'] == ('slot_id',)
    

def test_forbid_user_id(): 
    with pytest.raises(ValidationError) as exc_info:
        BookingCreate(slot_id=1, user_id=1)

    errors = exc_info.value.errors()

    assert len(errors) == 1
    assert errors[0]['type'] == 'extra_forbidden'
    assert errors[0]['loc'] == ('user_id',) 

def test_missing_slot_id():
    with pytest.raises(ValidationError) as exc_info:
        BookingCreate()

    errors = exc_info.value.errors()

    assert len(errors) == 1
    assert errors[0]['type'] == 'missing'
    assert errors[0]['loc'] == ('slot_id',)