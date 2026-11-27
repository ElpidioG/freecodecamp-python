full_dot = '●'
empty_dot = '○'

def create_character(name,strength,intelligence,charisma):
    if not isinstance(name, str):
        return 'The character name should be a string'
    if len(name) == 0:
        return 'The character should have a name'
    if len(name) > 10:
        return 'The character name is too long'
    if " " in name:
        return 'The character name should not contain spaces'
    if not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
        return 'All stats should be integers'
    if strength < 1 or intelligence < 1 or charisma < 1:
        return 'All stats should be no less than 1'
    if strength > 4 or intelligence > 4 or charisma > 4:
        return 'All stats should be no more than 4'
    if strength+intelligence+charisma != 7:
        return 'The character should start with 7 points'


    str_points = ''
    remaining_str = "○○○○○○○○○○"
    for i in range(strength):
        str_points = str_points+full_dot
    remaining_str = remaining_str[strength:]
    str_points = str_points+remaining_str

    int_points = ''
    remaining_int = "○○○○○○○○○○"
    for i in range(intelligence):
        int_points = int_points+full_dot
    remaining_int = remaining_int[intelligence:]
    int_points = int_points+remaining_int

    cha_points = ''
    remaining_cha = "○○○○○○○○○○"
    for i in range(charisma):
        cha_points = cha_points+full_dot
    remaining_cha = remaining_cha[charisma:]
    cha_points = cha_points+remaining_cha



    return f'{name}\nSTR {str_points}\nINT {int_points}\nCHA {cha_points}'


print(create_character('ren', 4, 2, 1))
