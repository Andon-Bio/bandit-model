from lanefinder import find

ABOUT = "The BandIt model of this repository, as it is"


def lanes(pixels):
    return [lane["x"] for lane in find(pixels)]
