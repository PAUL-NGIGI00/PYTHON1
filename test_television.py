"Unit tests for the Television class"
import pytest
from television import Television
 
 
def get_state(tv: Television) -> tuple[bool, int, int]:
    
    power_part, channel_part, volume_part = str(tv).split(", ")
    status = power_part.split(" = ")[1] == "True"
    channel = int(channel_part.split(" = ")[1])
    volume = int(volume_part.split(" = ")[1])
    return status, channel, volume
 
 
def get_muted(tv: Television) -> bool:
    "Reads the private muted flag directly"
    return tv._Television__muted
 
 
def test___init__():
    "Tests the __init__ method of the Television class"
    tv = Television()
    status, channel, volume = get_state(tv)
    assert status is False
    assert channel == 0
    assert volume == 0
    assert get_muted(tv) is False
 
 
def test_power_when_off():
    "Tests turning the television on from off"
    tv = Television()
    tv.power()
    status, _, _ = get_state(tv)
    assert status is True
 
 
def test_power_when_on():
    "Tests turning the television off from on"
    tv = Television()
    tv.power()
    tv.power()
    status, _, _ = get_state(tv)
    assert status is False
 
 
def test_mute_when_off():
    "Tests that mute does nothing while the tv is off"
    tv = Television()
    tv.mute()
    assert get_muted(tv) is False
 
 
def test_mute_when_on():
    "Tests muting the television while it's on"
    tv = Television()
    tv.power()
    tv.mute()
    assert get_muted(tv) is True
 
 
def test_mute_when_on_and_unmuted():
    "Tests unmuting the television by calling mute a second time"
    tv = Television()
    tv.power()
    tv.mute()
    tv.mute()
    assert get_muted(tv) is False
 
 
def test_channel_up_when_off():
    "Tests that channel_up does nothing while the tv is off"
    tv = Television()
    tv.channel_up()
    _, channel, _ = get_state(tv)
    assert channel == 0
 
 
def test_channel_up_when_on():
    "Tests increasing the channel while the tv is on"
    tv = Television()
    tv.power()
    tv.channel_up()
    _, channel, _ = get_state(tv)
    assert channel == 1
 
 
def test_channel_up_past_max():
    "Tests wrapping around to MIN_CHANNEL after passing MAX_CHANNEL"
    tv = Television()
    tv.power()
    for _ in range(Television.MAX_CHANNEL + 1):
        tv.channel_up()
    _, channel, _ = get_state(tv)
    assert channel == Television.MIN_CHANNEL
 
 
def test_channel_down_when_off():
    "Tests that channel_down does nothing while the tv is off"
    tv = Television()
    tv.channel_down()
    _, channel, _ = get_state(tv)
    assert channel == 0
 
 
def test_channel_down_when_on():
    "Tests decreasing the channel while the tv is on"
    tv = Television()
    tv.power()
    tv.channel_up()
    tv.channel_up()
    tv.channel_down()
    _, channel, _ = get_state(tv)
    assert channel == 1
 
 
def test_channel_down_past_min():
    "Tests wrapping around to MAX_CHANNEL after passing MIN_CHANNEL"
    tv = Television()
    tv.power()
    tv.channel_down()
    _, channel, _ = get_state(tv)
    assert channel == Television.MAX_CHANNEL
 
 
def test_volume_up_when_off():
    "Tests that volume_up does nothing while the tv is off"
    tv = Television()
    tv.volume_up()
    _, _, volume = get_state(tv)
    assert volume == 0
 
 
def test_volume_up_when_on():
    "Tests increasing the volume while the tv is on"
    tv = Television()
    tv.power()
    tv.volume_up()
    _, _, volume = get_state(tv)
    assert volume == 1
 
 
def test_volume_up_when_muted():
    "Tests that increasing volume while muted also unmutes the tv"
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.mute()
    assert get_muted(tv) is True
    tv.volume_up()
    _, _, volume = get_state(tv)
    assert get_muted(tv) is False
    assert volume == 2
 
 
def test_volume_up_past_max():
    "Tests that volume does not exceed MAX_VOLUME"
    tv = Television()
    tv.power()
    for _ in range(Television.MAX_VOLUME + 1):
        tv.volume_up()
    _, _, volume = get_state(tv)
    assert volume == Television.MAX_VOLUME
 
 
def test_volume_down_when_off():
    "Tests that volume_down does nothing while the tv is off"
    tv = Television()
    tv.volume_down()
    _, _, volume = get_state(tv)
    assert volume == 0
 
 
def test_volume_down_when_on():
    "Tests decreasing the volume while the tv is on"
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()
    tv.volume_down()
    _, _, volume = get_state(tv)
    assert volume == 1
 
 
def test_volume_down_when_muted():
    "Tests that decreasing volume while muted also unmutes the tv"
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()
    tv.mute()
    assert get_muted(tv) is True
    tv.volume_down()
    _, _, volume = get_state(tv)
    assert get_muted(tv) is False
    assert volume == 1
 
 
def test_volume_down_past_min():
    "Tests that volume does not go below MIN_VOLUME"
    tv = Television()
    tv.power()
    tv.volume_down()
    _, _, volume = get_state(tv)
    assert volume == Television.MIN_VOLUME