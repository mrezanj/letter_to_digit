pow_of_ten = tuple(
    zip(
        ["hundred", "thousand", "million", "billion", "trillion"],
        [100] + [10**item for item in range(3, 13, 3)],
    )
)


def word_to_number(word: str) -> int:
    """to recognize integer number from one word alphabetical number
    only number is valid as word not 'and' or ',' or anything else..."""
    word = word.lower()  # if user entered UPERCASE *
    digit_guid = zip(
        ["tw", "th", "fo", "fi", "si", "se", "ei", "ni"], range(2, 10)
    )  # this words start in 3 positions (e.g th → three , thirteen , threty)
    num = -1

    def give_num():
        return tuple(
            map(
                lambda target: target[1],
                filter(lambda item: word.startswith(item[0]), digit_guid),
            )
        )[0]

    match word:
        # case items are the items which we can not find algorithm for them
        case "zero":
            num = 0
        case "one":
            num = 1
        case "ten":
            num = 10
        case "eleven":
            num = 11
        case "twelve":
            num = 12
        case default:
            if word.endswith("teen"):  # such as nineteen , eighteen ,...
                num = 10 + give_num()
            elif word.endswith("ty"):  # like twenty , thirty ,...
                num = 10 * give_num()
            elif word in map(lambda i: i[0], pow_of_ten):
                num = tuple(item[1] for item in pow_of_ten if item[0] == word)[0]
            else:  #  else → numbers under 10
                num = give_num()

    return num if num != -1 else None


def formatter(final_number: int) -> str:
    """to format shape of number"""
    final_number = str(final_number)
    comma = 0  # this var helps to seprate each 3 digits by comma
    result = ""
    for char in final_number[::-1]:
        if comma % 3 == 0:
            result += ","
        result += char
        comma += 1
    result = "".join(reversed(list(result)))[:-1]
    return result


def input_to_number(user_input: str) -> int:
    """to determine integer number from whole alphabetical number using word_to_number() defined before"""
    final_sum = []
    user_input = user_input.lower()
    for old, new in dict.fromkeys(["-", ",", " and ", " & ", "&"], " ").items():
        user_input = user_input.replace(
            old, new
        )  # to ignore signs might be between user input
    parts = user_input.split()
    t = s = (
        0  # s for sum each part of final_sum, and t helps to append last part of final_sum
    )
    for item in parts:
        t += 1
        s = (
            s + word_to_number(item)
            if item not in map(lambda i: i[0], pow_of_ten)
            else s * word_to_number(item)
        )
        if item in [_[0] for _ in pow_of_ten[1:]] or t == len(parts):
            final_sum.append(s)
            s = 0

    return formatter(sum(final_sum))


def main():
    print("\n*be careful to write numbers correctly (order , logic & spelling)!\n")
    while 1:
        try:
            user_input = input("Enter your number in letters please {Q to Quit}: ")
            if user_input == "Q" or user_input == "q":
                break
            print(input_to_number(user_input=user_input))
        except IndexError:
            print(
                "you may entered an invalid number , check your writing & try again please :)"
            )
        except Exception as err:
            print("an unknown error occured !", err)
    print("\nGood luck dude")


if __name__ == "__main__":
    main()
