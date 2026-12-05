from collections import defaultdict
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


def main():
    input = "vrroyvrorbryvryvrrbrvrvyvvvbrrorrrrrrybbvbbbrvrvbryoryvobbbyorbvbrborrvvyvyobroyvbyyovyyvybryvorrbvbryyyrryrvvbyyvvyyyrrrvrbboryyrrovryvoyroovvvvbovrrvbbrrvyvbvvyrobrvvvrybbryvrrvrvrrvrbbyrrvvvrorybyrryrrbrrbvvyybrybbryyvvvyrrboryyyrvorovybbbyvyrbyvbbrbbbbobryyrvrvvobvvvoryybvybrbrvbyryovvvbvvoobbrbyrryrbrrrvybvrrrorbryrbvbvbbbyvyvyrbbbbryboboobrrbovyvvborvrvyyvryrvrrrbvryybvbvyrboyyvrovyobyobroryboboyvyroybrybbbryybrrrvvyyooyorrrbvvrroyryrvbbbrbbbyybrbybybybborvbrbbybrrrbboyyybbrvryyvovoyroobyrbbobrovovrvyrybobryvvbrbvyrbbbrvryvovrrvrybbvbvvvrrbbrvbrvvrbybryyyoovryobybvybbbrybvvorrrrbyyyvbvorrbrrrryrvobyrrbbybbrvbvvyyoovybyyyryyovrrrrbvbyorbbbbvrryvyoboybbbvvorbbbbvoybbrroryorrvvryyyybyoyyybyoyorvvyorrrrbryvybyrbvvrrrbrrrrryvybvbbvrbybborroyborbvrboyryyrovbbbbvbrvoyvvrybrrrrbvrvvbvyyvbvbvyyrbvvrvrrbrybvrrybbbovvobrrrvvryvbrbrorryrrobrybbrrvrryrybyyorbvovbooryvrbybrroyvovobvbyvbryryvvrvrrrrborbbborbyrbryorbrorbrybrbbrvyryyvroyvbvyrvbroyrrvrvyyyrovoobbrrorvbyrrryryboyyoovrbobbobvr"
    print(f"distance for {input} => {get_distance(input)}")


if __name__ == "__main__":
    sys.exit(main())
