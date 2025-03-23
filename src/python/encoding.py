def encoder(value):
    '''
    args :
    value : ip adress as str
    return ip as hex value
    exemple :
    encoder("128.0.0.5")
    >>> 80000005
    '''
    values = value.split(".")
    result = ""
    for i in values:
        if len(str(hex(int(i)))[2::].upper()) ==2:
            result += str(hex(int(i)))[2::].upper()
        else :
            result += "0" + str(hex(int(i)))[2::].upper()
    return result

def decoder(value):
    '''
    args :
    value : hex as str
    return readable ip 
    exemple :
    encoder("80000005")
    >>> 128.0.0.5
    '''
    hex_list = []
    for i in range(0, len(value)-1, 2):
        hex_list.append(value[i] + value[i+1])
    ip = ""
    for i in hex_list:
        ip += str(int(i, 16)) + "."
    return ip[:-1]
