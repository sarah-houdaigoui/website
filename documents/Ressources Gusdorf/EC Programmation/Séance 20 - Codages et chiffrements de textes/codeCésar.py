def corresp_l_c(lettre) :
    if lettre != " " :
        return ord(lettre)-96
    else :
        return 0

def corresp_c_l(chiffre) :
    if chiffre != 0 :
        return chr(chiffre+96)
    else :
        return " "

def César(message, d) :
    message_codé = ""
    for l in message :
        c_l = corresp_l_c(l)
        c_l_codé = c_l + d
        if c_l_codé > 26 :
            c_l_codé = c_l_codé - 26
        l_codé = corresp_c_l(c_l_codé)
        message_codé+= l_codé
    return message_codé