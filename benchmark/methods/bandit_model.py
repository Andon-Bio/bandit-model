from lanefinder import find

ABOUT = "The BandIt model of this repository, as it is"


def lanes(pixels, bright):
    return [lane["x"] for lane in find(pixels, bright)]
