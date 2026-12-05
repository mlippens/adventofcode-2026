from ast import JoinedStr
from collections import defaultdict
from functools import reduce
import sys


patterns = ["r", "o", "y", "g", "b", "v"]
map_by_pattern = defaultdict(dict[str, int])
for index, pattern in enumerate(patterns):
    distances: dict[str, int] = {}
    distances[pattern] = len(patterns)
    for distance_index, distance_pattern in enumerate(patterns):
        if distance_index == index:
            continue
        if distance_index < index:
            distances[distance_pattern] = len(patterns) - abs(distance_index - index)
        else:
            distances[distance_pattern] = abs(distance_index - index)
    map_by_pattern[pattern] = distances


class FrequencyMap:
    _map: dict[str, int]

    def __init__(self, input: str):
        self._map = {}
        for c in input:
            self._map.setdefault(c, 0)
            self._map[c] += 1

    def get(self, char: str):
        return self._map.get(char, 0)

    def empty_and_get(self, char: str) -> int:
        amount = self._map.get(char, 0)
        self._map[char] = 0
        return amount

    def is_empty(self) -> bool:
        return reduce(lambda res, x: res + x, self._map.values()) == 0


def get_distance(input: str):
    # peek at first, and calculate the distance to start with
    # we always start at 'r'
    result = map_by_pattern["r"][input[0]]
    print(f"initial distance {result}")
    for index, color in enumerate(input):
        if index + 1 == len(input):
            return result
        dist = map_by_pattern[color]
        next_char = input[index + 1]
        print(f"distance from {color} => {next_char} = {dist[next_char]}")
        result += map_by_pattern[color][input[index + 1]]


def get_longest_path(input: str):
    freq_map = FrequencyMap(input=input)

    result = []
    # start position is always an r, so that's always the first result
    current = "r"
    for i in range(freq_map.empty_and_get(current)):
        result.append(current)

    print(f"first result {result}")
    while not freq_map.is_empty():
        distances = map_by_pattern[current]
        max_distance = 0
        new_current = None
        print(f"distances for {current} => {distances}")
        for item, distance in distances.items():
            if item is current:
                continue
            if freq_map.get(item) == 0:
                continue
            if distance > max_distance:
                max_distance = distance
                new_current = item
        print(
            f"current {current} new furthest item selected: {new_current}, distance {max_distance}"
        )
        if new_current is None:
            raise Exception("Could not find new furthest item!")

        current = new_current
        for i in range(freq_map.empty_and_get(current)):
            result.append(current)
    return "".join(result)


def main():
    # input = "vrvbvg"
    input = "vrroyvrorbryvryvrrbrvrvyvvvbrrorrrrrrybbvbbbrvrvbryoryvobbbyorbvbrborrvvyvyobroyvbyyovyyvybryvorrbvbryyyrryrvvbyyvvyyyrrrvrbboryyrrovryvoyroovvvvbovrrvbbrrvyvbvvyrobrvvvrybbryvrrvrvrrvrbbyrrvvvrorybyrryrrbrrbvvyybrybbryyvvvyrrboryyyrvorovybbbyvyrbyvbbrbbbbobryyrvrvvobvvvoryybvybrbrvbyryovvvbvvoobbrbyrryrbrrrvybvrrrorbryrbvbvbbbyvyvyrbbbbryboboobrrbovyvvborvrvyyvryrvrrrbvryybvbvyrboyyvrovyobyobroryboboyvyroybrybbbryybrrrvvyyooyorrrbvvrroyryrvbbbrbbbyybrbybybybborvbrbbybrrrbboyyybbrvryyvovoyroobyrbbobrovovrvyrybobryvvbrbvyrbbbrvryvovrrvrybbvbvvvrrbbrvbrvvrbybryyyoovryobybvybbbrybvvorrrrbyyyvbvorrbrrrryrvobyrrbbybbrvbvvyyoovybyyyryyovrrrrbvbyorbbbbvrryvyoboybbbvvorbbbbvoybbrroryorrvvryyyybyoyyybyoyorvvyorrrrbryvybyrbvvrrrbrrrrryvybvbbvrbybborroyborbvrboyryyrovbbbbvbrvoyvvrybrrrrbvrvvbvyyvbvbvyyrbvvrvrrbrybvrrybbbovvobrrrvvryvbrbrorryrrobrybbrrvrryrybyyorbvovbooryvrbybrroyvovobvbyvbryryvvrvrrrrborbbborbyrbryorbrorbrybrbbrvyryyvroyvbvyrvbroyrrvrvyyyrovoobbrrorvbyrrryryboyyoovrbobbobvr"
    longest_pattern = get_longest_path(input)
    print(f"longest pattern for {input} => {longest_pattern}")
    print(
        f"distance for longest pattern {longest_pattern} => {get_distance(longest_pattern)}"
    )


if __name__ == "__main__":
    sys.exit(main())
