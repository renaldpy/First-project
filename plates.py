punct = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "[", "]", "{", "}", ";", "\",","/" ,"<",">","?",":","|"]
lett = ["['a']","['b']","['c']","['d']","['e']","['f']","['g']","['h']","['i']","['j']","['k']","['l']","['m']","['n']"
,"['o']","['p']","['q']","['r']","['s']","['t']","['u']","['v']","['w']","['x']","['y']","['z']",
"['A']","['B']","['C']","['D']","['E']","['F']","['G']","['H']","['I']","['J']","['K']","['L']","['M']","['N']"
,"['O']","['P']","['Q']","['R']","['S']","['T']","['U']","['V']","['W']","['X']","['Y']","['Z']"]

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    set= []
    for i in range(0,len(s)):
        set.append(s[i])

    x = -1
    y = 0
    num_count = 0
    while x < len(set)-1:
        x+=1
        y+=1
        strng = ""
        for i in set[x:y]:
            strng += i
            if strng.isdigit():
                if num_count == 0 and strng == '0':
                    return False
                else:
                    num_count += 1
            if strng.isdigit() == False and num_count > 0:
                return False


    for char in set:
        #lenght check
        if len(set) >= 2 and len(set) <= 6:
            #punct check
            if set not in punct:
                #first two letters check
                if str(set[0:1]) in lett or str(set[1:0]) in lett:
                    return True


main()