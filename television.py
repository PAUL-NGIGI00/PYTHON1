class Television:
    "Television sim with power, mute, channel and volume controls"
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3
    
    def __init__(self) -> None:
        "Starts the TV off with minimum volume and channel"
        self.__status = False
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL
        
    def power(self) -> None:
        "Turns the TV on or off"
        self.__status = not self.__status

    def mute(self) -> None:
        "Turn mute on or off, does nothing if TV is off"
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        "Increase the channel by one, wrapping around to MIN_CHANNEl at the max"
        if self.__status:
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        "Decrease the channel by one, wrapping around to MAX_CHANNEL at the min"
        if self.__status:
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self)  -> None:
        "Increase the volume by one, unmuting if muted. Does nothing if at max volume"
        if self.__status:
            if self.__muted:
                self.__muted = False  
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        "Decrease the volume by one, unmuting if muted. Does nothing if at min volume"
        if self.__status:
            if self.__muted:
                self.__muted = False   
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        "Return a string showing the TV's current power, channel, and volume"
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}"
    
