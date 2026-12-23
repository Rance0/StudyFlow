from datetime import datetime
from enum import Enum

class BookingStatus(Enum):
    OPEN = '开放'
    OCCUPIED = '已占用'
    EXPIRED = '已过期'

class SlotOccupiedError(Exception):
    pass

class SlotExpiredError(Exception):
    pass

def get_booking_status(
    now: datetime,
    start_at: datetime,
    is_booked: bool
) -> BookingStatus:
    if now >= start_at:
        return BookingStatus.EXPIRED
    if is_booked:
        return BookingStatus.OCCUPIED
    return BookingStatus.OPEN

def ensure_bookable(
        now: datetime,
        start_at: datetime,
        is_booked: bool
) -> None:
    status = get_booking_status(now, start_at, is_booked)
    if status == BookingStatus.EXPIRED:
        raise SlotExpiredError('时段已过期')
    if status == BookingStatus.OCCUPIED:
        raise SlotOccupiedError('时段已被占用')