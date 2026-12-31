# The In Between: Slot Finder

The In Between is a candid wedding and event videography business in Oman.
This repository holds the code for requirement BR-01.

## What it does
Finds the earliest free filming date and start time within 90 days.
It skips blocked days and slots that are already booked, and returns None
when nothing is free. So if a client requests a date, the function will tell me which day is first available that is not booked and I won't have to look through my calendar.

## Files
- slot_finder.py: the function find_earliest_slot
- test_slot_finder.py: 9 unit tests (6 path tests and 3 scenario tests)

## How to run the tests
python -m unittest test_slot_finder -v

## Requirements
- BR-01: Earliest available filming slot
- BR-02: Booking confirmation and event reminder
## Known limitations
- The function does not stop two clients from booking the same slot at the same moment. The booking system must lock the slot first.
- It assumes one filming team, so only one event can happen at a time.
