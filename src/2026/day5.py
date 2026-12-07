from utils.utils import read_input


def basic_input(cur_val, button_val):
    if cur_val == 0:
        return button_val
    else:
        return int(str(cur_val) + str(button_val))

def star_input(cur_val, button_val):
    return cur_val * button_val

def slash_input(cur_val, button_val):
    return cur_val // button_val

def replace_input(cur_val, button_val):
    return int(str(cur_val).replace(str(button_val[0]), str(button_val[1])))

def octal_input(cur_val, _):
    return int(oct(cur_val).removeprefix("0o"))

def bksp_input(cur_val, _):
    if len(str(cur_val)) == 1:
        return 0
    else:
        return int(str(cur_val)[:-1])

class Button:
    def __init__(self, button):
        self.raw_val = button
        if "*" in button:
            self._push = star_input
            self.button_val = int(button.strip("[]*"))
        elif "/" in button:
            self._push = slash_input
            self.button_val = int(button.strip("[]/"))
        elif "->" in button:
            self._push = replace_input
            self.button_val = list(map(int, button.strip("[]").split("->")))
        elif "oct" in button:
            self._push = octal_input
            self.button_val = None
        elif "bksp" in button:
            self._push = bksp_input
            self.button_val = None
        else:
            self._push = basic_input
            self.button_val = int(button.strip("[]"))

    def push(self, cur_val):
        new_val = self._push(cur_val, self.button_val)
        if len(str(new_val)) > 4:
            return cur_val
        else:
            return new_val

def push_next(pushes):
    num_presses, cur_val = pushes.pop()

    if part == 1 and num_presses == 3:
        return pushes

    for b in buttons:
        new_val = b.push(cur_val)
        if new_val not in DISTINCT_NUMS:
            DISTINCT_NUMS.add(new_val)
            pushes.append([num_presses + 1, new_val])

    return pushes


if __name__ == "__main__":
    raw_buttons = read_input(2026, 5, source="real")[0].split(" ")
    buttons = [Button(b) for b in raw_buttons]

    for part in [1, 2]:
        DISTINCT_NUMS = set(b.push(0) for b in buttons)
        pushes = [[1, b.push(0)] for b in buttons]
        
        while pushes != []:
            pushes = push_next(pushes)

        print(f"PART {part}: {sum(DISTINCT_NUMS)}")


    # for b in buttons:
    #     push_next(0, b)

    # print(f"PART 1: {sum(DISTINCT_NUMS)}")

    # part = 2
    # DISTINCT_NUMS = set()
    # for b in buttons:
    #     push_next(0, b)