def abbrev_name(name):
    first, last = name.split()
    return first[0].upper() + "." + last[0].upper()
print(abbrev_name("nehayel hossain"))