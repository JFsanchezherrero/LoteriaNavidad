##########################################################
def print_sepLine(char, num):
    string = char * num
    print (string)
    
##########################################################
def file2dictionary(file2read, split_char):
    """Read file and generate a dictionary"""
    d = {}
    with open(file2read) as f:
        for line in f:
            line = line.rstrip('\n')
            (key, val) = line.split(split_char)
            d[key] = val

    return(d)


##########################################################   
def print_time ():
    from datetime import datetime
    import time

    """Prints time stamp in human readable format: month/day/year, hour:minute:seconds."""
    now = datetime.now()
    date_time = now.strftime("%m/%d/%Y, %H:%M:%S")
    print ('\t' + date_time + '\n')


##########################################################
def sorteo(dictionary_numeros=dict):
    
    total_ganado = 0.0
    total_jugado = 0.0

    results_sorteo = obtener_datos()

    for num in dictionary_numeros.keys():
        info_num = dictionary_numeros[num].split("-")
        jugado=info_num[0]
        ident = info_num[1]
        
        ganado_decimo = consultar(int(num), results_sorteo)
        he_ganado = max(float(jugado) * ganado_decimo / 20, 0)
        total_ganado += he_ganado
        total_jugado += float(jugado)
        print_sepLine("*", 50)
        print(
            "Número: " + num + "\n",
            "  Jugado: " + str(jugado) + " euros" + "\n",
            "  Ganado: " + str(he_ganado) + " euros" + "\n",
            "  Ident: " + ident + "\n",
        )
        
    print("\n=============================")
    print("Total Jugado = " + "{0:10.2f}".format(total_jugado), "euros")
    print("Total Ganado = " + "{0:10.2f}".format(total_ganado), "euros")
    print("Saldo        = " + "{0:10.2f}".format(total_ganado - total_jugado), "euros")

    print()
    print()



##########################################################
def consultar(n, result_sorteo):
    # print the json response 
    #print(data_json)
    
    premio=0
    try:
        premio = int(result_sorteo[str(n)])
        
    except KeyError:
        print()
    
    return premio




##########################################################
def obtener_datos():
    import json
    import urllib.request

    url_json_Navidad = "https://api-loteria.pabloclementeperez.com/output/LoteriaNavidad.json"
    respuesta = urllib.request.urlopen(url_json_Navidad)

    # storing the JSON response  
    # from url in data 
    data_json = json.loads(respuesta.read()) 

    return data_json