def eh_tabuleiro(tab):
    """
    Verifica se o argumento tab corresponde a um tabuleiro válido.

    Um tabuleiro válido tem entre 2 e 100 linhas e colunas.
    Um tabuleiro é representado por um tuplo de tuplos, no qual todos os tuplos internos têm a mesma dimensão.
    Os valores dentro dos tuplos podem ser: 1 (peça do jogador que começa), -1 (peça do adversário) e 0 (posição vazia).
    
    Parâmetros:
        tab (qualquer tipo) - tabuleiro a verificar

    Devolve:
        bool: True se tab for um tabuleiro válido, False se não for."""

    #Verifica se o tabuleiro é um tuplo e se tem entre 2 e 100 linhas
    if type(tab)!=tuple or len(tab)<2 or len(tab)>100:
        return False
    
    possible_values=(-1,0,1)
    
    for i in tab:
        #Verifica se cada linha de tab é um tuplo e se têm todos o mesmo número de valores
        if type(i)!= tuple or len(i)!= len(tab[0]):
            return False
        
        #Verifica se cada valor da linha é um dos valores possíveis
        for val in i:
            if type(val)!=int or val not in possible_values:
                return False
    
    #Obtém o número de colunas
    ncols = len(tab[0])

    #Verifica se o número de colunas está entre 2 e 100
    if ncols not in range(2,101):
        return False

    return True

def eh_posicao(pos):
    """Verifica se o argumento pos corresponde a uma posição válida.

    Uma posição válida é um inteiro positivo menor que 10000, já que não pode haver mais que 10000 posições
    num tabuleiro válido
    
    Parâmetros:
        pos (qualquer tipo) - posição a verificar

    Devolve:
        bool: True se pos for uma posição válida, False se não for."""
    
    #Verifica que a posição é um inteiro positivo menor que 10000
    if type(pos)==int and pos>0 and pos<10000:
        return True
    return False

def obtem_dimensao(tab):
    """Recebe um tabuleiro, assumido válido, e devolve um tuplo formado pelo número de linhas, m, e colunas, n, do tabuleiro.
    
    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro

    Devolve:
        tuplo: (m,n)."""

    m= len(tab)
    n=len(tab[0])
    return (m,n)

def num_posicoes(tab):
    """Recebe um tabuleiro, e devolve o número de posições que o tabuleiro contém, caso este seja válido.
    Caso não seja um tabuleiro válido, levanta uma exceção ValueError
    
    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro

    Devolve:
        int: Número de posições.

    Exceções:
        ValueError: Levantada caso o tabuleiro não seja válido
    """

    #Verifica se o tabuleiro é válido
    if not eh_tabuleiro(tab):
        raise ValueError("num_posicoes: argumento invalido")
    return obtem_dimensao(tab)[0]*obtem_dimensao(tab)[1]

def eh_posicao_valida(tab,pos):
    """Recebe um tabuleiro e uma posição, verifica se são válidos, e, se forem, verifica se a posição pertence ao tabuleiro.
    Caso os argumentos não sejam válidos, levanta uma exceção ValueError
    
    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição

    Devolve:
        bool: True se pos for uma posição do tabuleiro, False se não for.

    Exceções:
        ValueError: Levantada caso o tabuleiro ou a posição não sejam válidos
    """
    if not (eh_posicao(pos) and eh_tabuleiro(tab)):
        raise ValueError("eh_posicao_valida: argumentos invalidos")
    
    if pos> num_posicoes(tab):
        return False
    return True

def eh_coordenada_valida(tab,coord):
    """Recebe um tabuleiro e um par de coordenadas e verifica se as coordenadas pertencem ao tabuleiro.
    Um par de coordenadas pertence a um tabuleiro se ambas forem positivas e menores que a dimensão do tabuleiro no respetivo eixo

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        coord (tuplo(int,int)) - par de coordenadas

    Devolve:
        bool: True se coord é um par de coordenadas do tabuleiro, False se não for.
    """
    x,y=coord
    dim_x,dim_y=obtem_dimensao(tab)

    #Verifica se o par de coordenadas pertence ao tabuleiro
    if x <0 or y<0 or x>=dim_x or y>=dim_y:
        return False
    return True

def argumentos_invalidos(tab,pos,func):
    """Recebe um tabuleiro, uma posição e o nome da função que a chamou. Verifica se o tabuleiro e a posição são válidos, e se forem,
    verifica se a posição pertence ao tabuleiro. Se alguma das verificações falhar, lança uma exceção ValueError, no qual utiliza o argumento func
    para identificar a função em que a verificação dos argumentos falhou.
    
    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição
        func(str) - nome da função

    Exceções:
        ValueError: Lançada caso as verificações falhem
    """
    if not (eh_posicao(pos) and eh_tabuleiro(tab) and eh_posicao_valida(tab,pos)) :
        raise ValueError(func + ": argumentos invalidos")

def pos_to_coord(tab,pos):
    """Converte uma posição em coordenadas

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos(int) - posição

    Devolve:
        tuplo (x,y): x é o número da linha e y é o número da coluna
    """
    ncols = obtem_dimensao(tab)[1]
    
    y=(pos-1) % ncols
    x=(pos-1) // ncols
    return (x,y)

def coord_to_pos(tab,coord):
    """Converte coordenadas numa posição

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        coord (tuplo(int,int)) - coordenadas

    Devolve:
        int: posição
    """
    x=coord[0]
    y=coord[1]
    
    ncols = obtem_dimensao(tab)[1]

    pos = y+(x)*ncols+1 
    return pos

def obtem_valor(tab,pos):
    """Recebe um tabuleiro e uma posição, verifica a sua validade, e devolve o valor associado a essa posição no tabuleiro

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição

    Devolve:
        int: Valor na posição "pos", pode ser 1 (peça do jogador que começa), 0 (posição vazia) ou -1 (peça do adversário)
    
    Exceções:
        Não levanta exceções por si, mas utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de
        argumentos inválidos
    """

    argumentos_invalidos(tab,pos,"obtem_valor")

    x,y=pos_to_coord(tab,pos)
    return tab[x][y]

def obtem_valor_coord(tab,coord):
    """Recebe um tabuleiro e um par de coordenadas e devolve o valor associado a essas coordenadas no tabuleiro

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        coord (tuplo(int,int)) - par de coordenadas

    Devolve:
        int: Valor das coordenadas "coord", pode ser 1 (peça do jogador que começa), 0 (posição vazia) ou -1 (peça do adversário)
    """
    x,y=coord
    return tab[x][y]

def obtem_coluna(tab,pos):
    """Recebe um tabuleiro e uma posição, verifica a sua validade, e devolve a coluna onde se encontra essa posição no tabuleiro

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição

    Devolve:
        tuplo(int,int,int,...): tuplo que contém as posições que pertencem à coluna de pos, ordenadas de menor a maior
    
    Exceções:
        Não levanta exceções por si, mas utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de
        argumentos inválidos
    """
    argumentos_invalidos(tab,pos,"obtem_coluna")
    
    dim_tab= obtem_dimensao(tab)

    ncols = dim_tab[1]
    nlinhas= dim_tab[0]
    y = pos_to_coord(tab,pos)[1]

    col=()
    for i in range(nlinhas):
        dy=i*ncols+1
        col+=(y+dy,)

    return col

def obtem_linha(tab,pos):
    """Recebe um tabuleiro e uma posição, verifica a sua validade, e devolve a linha onde se encontra essa posição no tabuleiro

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição

    Devolve:
        tuplo(int,int,int,...): tuplo que contém as posições que pertencem à linha de pos, ordenadas de menor a maior
    
    Exceções:
        Não levanta exceções por si, mas utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de
        argumentos inválidos
    """
    argumentos_invalidos(tab,pos,"obtem_linha")
    
    ncols = obtem_dimensao(tab)[1]
    x = pos_to_coord(tab,pos)[0]
    
    line=()
    for i in range(ncols):
        dx= 1+i
        line+=(x*ncols+dx,)

    return line

def obtem_diagonais(tab,pos):
    """Recebe um tabuleiro e uma posição, verifica a sua validade, e devolve a diagonal e a antidiagonal onde se encontra essa posição no tabuleiro

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição

    Devolve:
        tuplo(tuplo(int,int,int,...),tuplo(int,int,int,...)): tuplo que contém dois tuplos, o primeiro contém as posições que pertencem
            à diagonal de pos, ordenadas de menor a maior, e o segundo contém as posições que pertencem à antidiagonal de pos, ordenadas de
            menor a maior.
    
    Exceções:
        Não levanta exceções por si, mas utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de
        argumentos inválidos
    """
    argumentos_invalidos(tab,pos,"obtem_diagonais")
    
    ncols=obtem_dimensao(tab)[1]

    coord = pos_to_coord(tab,pos)
    x_pos=coord[0]
    y_pos=coord[1]

    #Obtém os primeiros elementos da diagonal e da antidiagonal                                                                                                                                                                                                                                                                                                                       
    diag_val=(x_pos-y_pos,0)
    adiag_val=(x_pos+y_pos,0)

    diag=()
    adiag=()  

    for i in range(ncols):
        pos_dval=coord_to_pos(tab,diag_val)
        pos_adval=coord_to_pos(tab,adiag_val)
        
        if eh_posicao(pos_dval) and eh_posicao_valida(tab,pos_dval):
            diag+=(pos_dval,)

        if eh_posicao(pos_adval) and eh_posicao_valida(tab,pos_adval):
            adiag+=(pos_adval,)
        
        #Aplica um offset às coordenadas do último elemento da diagonal e antidiagonal para dar o próximo
        diag_val=(diag_val[0]+1,diag_val[1]+1)
        adiag_val=(adiag_val[0]-1,adiag_val[1]+1)

    
    return (diag,adiag)
        
def tabuleiro_para_str(tab):
    """Recebe um tabuleiro verifica a sua validade, e devolve uma string contendo a representação gráfica do tabuleiro

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro

    Devolve:
        string: Representação gráfica do tabuleiro
    
    Exceções:
        ValueError: Levantada caso o tabuleiro não seja válido
    """
    if not eh_tabuleiro(tab):
        raise ValueError("tabuleiro_para_str: argumento invalido")
    
    s=""
    
    for line_num in range(len(tab)):
        line = tab[line_num]
        
        for val_num in range(len(line)):
            val = line[val_num]
            
            if val_num != 0:
                s+="---"
            
            if val == 1:
                s+="X"
            
            elif val==0:
                s+="+"
            else:
                s+="O"
        
        if line_num==len(tab)-1:
            break

        s+="\n" 
        
        for i in range(len(line)):
            if i==len(line)-1:
                s+="|"
                break
            s+="|   "
             
        s+="\n"
        
    return s

def eh_posicao_livre(tab,pos):
    """Recebe um tabuleiro e uma posição, verifica a sua validade, e verifica se a posição está livre (se o seu valor no tabuleiro é 0)

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição

    Devolve:
        bool: True se a posição estiver livre, False caso contrário
    
    Exceções:
        Não levanta exceções por si, mas utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de
        argumentos inválidos
    """
    argumentos_invalidos(tab,pos,"eh_posicao_livre")

    if obtem_valor(tab,pos)==0:
        return True
    return False

def obtem_posicoes_livres(tab):
    """Recebe um tabuleiro,verifica a sua validade, e devolve as posições livres do tabuleiro, ordenadas de menor a maior

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro

    Devolve:
        tuplo(int,int,int,...) - tuplo com as posições livres do tabuleiro, por ordem crescente
    
    Exceções:
        Não levanta exceções por si, mas utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de
        argumentos inválidos
    """
    if not eh_tabuleiro(tab):
        raise ValueError("obtem_posicoes_livres: argumento invalido")
    
    posicoes_livres=()
    for pos in range(num_posicoes(tab)):
        
        if eh_posicao_livre(tab,pos+1):
            posicoes_livres+=(pos+1,)
    
    return posicoes_livres

def obtem_posicoes_jogador(tab,jog):
    """Recebe um tabuleiro e um inteiro que representa um jogador,verifica a sua validade, e devolve as posições que correspondem
    às peças do jogador no tabuleiro, ordenadas de menor a maior

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        jog (int) - inteiro que representa um jogador. 1 para as peças pretas, -1 para as peças brancas

    Devolve:
        tuplo(int,int,int,...) - tuplo com as posições correspondentes ao jogador do tabuleiro, por ordem crescente
    
    Exceções:
        ValueError: Levantada caso o tabuleiro ou o inteiro jog sejam inválidos
    """
    if not (eh_tabuleiro(tab) and jog in (-1,1) and type(jog)==int):
        raise ValueError("obtem_posicoes_jogador: argumentos invalidos")
    
    posicoes_jogador=()

    for pos in range(num_posicoes(tab)):
        if obtem_valor(tab,pos+1)==jog:
            posicoes_jogador+=(pos+1,)
    return posicoes_jogador

def Chebyshev_dist(tab,pos1,pos2):
    """Recebe um tabuleiro e duas posições, e devolve a distância entre eles, definida como a distância de Chebyshev

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos1(int) - primeira posição
        pos2(int) - segunda posição

    Devolve:
        int - Distância entre as duas posições
    """
    argumentos_invalidos(tab,pos1,"Chebyshev_dist")
    argumentos_invalidos(tab,pos2,"Chebyshev_dist")

    x_1,y_1=pos_to_coord(tab,pos1)
    x_2,y_2=pos_to_coord(tab,pos2)

    return max(abs(x_1-x_2),abs(y_1-y_2))

def obtem_posicoes_adjacentes(tab,pos):
    """Recebe um tabuleiro e uma posição,verifica a sua validade, e devolve as posições adjacentes à posição pos, ordenadas de menor a maior.
    Considera-se que uma posição é adjacente a outra se a distância de Chebyshev entre elas for igual a 1.

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição

    Devolve:
        tuplo(int,int,int,...) - tuplo com as posições adjacentes a "pos", por ordem crescente
    
    Exceções:
        Não levanta exceções por si, mas utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de
        argumentos inválidos
    """
    argumentos_invalidos(tab,pos,"obtem_posicoes_adjacentes")
    
    coord_pos = pos_to_coord(tab,pos)
    x_pos=coord_pos[0]
    y_pos=coord_pos[1]

    posicoes_adjacentes=[]

    dim = obtem_dimensao(tab)
    nlines=dim[0]
    ncols=dim[1]

    #As posições adjacentes são encontradas através das coordenadas da posição pos
    for i in range (-1,2):
        for j in range (-1,2):
            if x_pos+i>=0 and y_pos+j>=0 and x_pos+i<nlines and y_pos+j<ncols:
                coord_adj=(x_pos+i,y_pos+j)
                if i!=0 or j!=0:
                    posicoes_adjacentes+=[coord_to_pos(tab,coord_adj)]
            
    return tuple(posicoes_adjacentes)

def centro_tabuleiro(tab):
    """Recebe um tabuleiro,verifica a sua validade, e devolve a posição correspondente ao centro do tabuleiro.
        Essa posição é calculada segundo a fórmula (m//2)*n + n//2 + 1, em que m é o número de linhas do tabuleiro e n o
        número de colunas.

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro

    Devolve:
        int - posição correspondente ao centro do tabuleiro
    
    Exceções:
        Não levanta exceções por si, mas utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de
        argumentos inválidos
    """
    if not eh_tabuleiro(tab):
        raise ValueError("centro_tabuleiro: argumento invalido")
    
    dim_tab=obtem_dimensao(tab)

    m=dim_tab[0]
    n=dim_tab[1]
    return (m//2)*n + n//2 + 1

def ordena_posicoes_tabuleiro(tab,tup):
    """Recebe um tabuleiro e um tuplo de posições,verifica a sua validade, e ordena as posições do tuplo por distância ao centro do tabuleiro.
        Caso duas posições tenham a mesma distância ao centro, ordena-as da menor para a maior

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        tup (tuplo de inteiros) - tuplo de posições

    Devolve:
        tuplo(int,int,int,...) - tuplo com as posições de tup, por ordem crescente da distância ao centro do tabuleiro
    
    Exceções:
        ValueError: Levantada caso "tup" não seja um tuplo, "tab" não seja um tabuleiro válido, e caso haja posições repetidas em "tup"
        Utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de posições inválidas no tuplo de posições
    """
    if type(tup)!=tuple or not(eh_tabuleiro(tab)):
        raise ValueError("ordena_posicoes_tabuleiro: argumentos invalidos")
    
    centro = centro_tabuleiro(tab)

    #Utiliza listas para tornar o código mais eficiente
    pos_lis = list(tup)
    
    pos1_coords = pos_to_coord(tab,centro)
    xpos1=pos1_coords[0]
    ypos1=pos1_coords[1]
    
    dim_tab=obtem_dimensao(tab)
    dim_x=dim_tab[0]
    dim_y=dim_tab[1]
    
    #Calcula a distância máxima que qualquer posição pode estar no tabuleiro
    max_distance = max(xpos1,ypos1,dim_x-xpos1-1,dim_y-ypos1-1)+1
    
    ordered_pos_lis = [[] for _ in range(max_distance)]

    for i in range(len(pos_lis)):
        pos2 = pos_lis[i]
        argumentos_invalidos(tab,pos2,"ordena_posicoes_tabuleiro")

        dist = Chebyshev_dist(tab,centro,pos2)

        if pos2 in ordered_pos_lis[dist]: #existem dois numeros da mesma posição no argumento tup
            raise ValueError("ordena_posicoes_tabuleiro: argumentos invalidos")

        ordered_pos_lis[dist]+=[pos2]
    
    ordered_pos_tup=()

    for dist in ordered_pos_lis:
        for pos in dist:
            ordered_pos_tup+=(pos,)
    return ordered_pos_tup

def marca_posicao(tab,pos,jog):
    """Recebe um tabuleiro, uma posição livre e um inteiro correspondente a um jogador,verifica a sua validade, e devolve
       um tabuleiro em que "pos" tem o valor "jog", ou seja, marca a posição "pos" com a peça do jogador "jog"

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição
        jog (int) - jogador, pode ser 1 ou -1

    Devolve:
        tuplo(tuplo(int,int,...),tuplo(int,int,...),...) - tabuleiro original, modificado para ter a posição "pos" com o valor do jogador
    
    Exceções:
        ValueError: Levantada caso jog não seja um inteiro equivalente a -1 ou 1, e caso pos não seja uma posição livre
        Utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de um tabuleiro ou posição inválidos
    """
    argumentos_invalidos(tab,pos,"marca_posicao")
    if not (jog in (-1,1) and type(jog)==int and eh_posicao_livre(tab,pos)):
        raise ValueError("marca_posicao: argumentos invalidos")
    
    x,y=pos_to_coord(tab,pos)
    
    new_line=tab[x][:y]+(jog,)+tab[x][y+1:]
    new_tab=tab[:x]+(new_line,)+tab[x+1:]
    return new_tab

def obtem_coordenadas_adjacentes_jogador(tab,pos,jog):
    """Recebe um tabuleiro, uma posição e um inteiro correspondente a um jogador,verifica a sua validade, e devolve as posições adjacentes
    a pos cujo valor seja igual ao calor de jog.

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição
        jog (int) - jogador, pode ser 1 ou -1

    Devolve:
        tuplo(int,int,int,...) - tuplo com as posições adjacentes a "pos" que tenham valor igual a "jog", por ordem crescente
    
    """
    x_pos,y_pos=pos_to_coord(tab,pos)

    coordenadas_adjacentes=[]

    nlines,ncols = obtem_dimensao(tab)

    for i in range (-1,2):
        for j in range (-1,2):
            if x_pos+i>=0 and y_pos+j>=0 and x_pos+i<nlines and y_pos+j<ncols:
                coord_adj=(x_pos+i,y_pos+j)

                if (i!=0 or j!=0) and obtem_valor_coord(tab,coord_adj)==jog:
                    coordenadas_adjacentes+=[coord_adj]

    return coordenadas_adjacentes

def verifica_k_linhas(tab,pos,jog,k):
    """Recebe um tabuleiro, uma posição, um inteiro correspondente a um jogador e outro inteiro, k, correspondente a um número 
       de peças consecutivas, verifica a sua validade, e verifica se existe uma sequência de pelo menos k peças do jogador "jog"
       consecutivas que contenha uma peça na posição pos

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        pos (int) - posição
        jog (int) - jogador, pode ser 1 ou -1
        k (int) - número de peças consecutivas

    Devolve:
        bool - True se existir uma sequência de peças de acordo com as condições estabelecidas, False caso contrário
    
    Exceções:
        ValueError: Levantada caso jog não seja um inteiro equivalente a -1 ou 1, e caso k não seja um inteiro positivo
        Utiliza a função auxiliar "argumentos_invalidos" para levantar um ValueError no caso de um tabuleiro ou posição inválidos
    """
    argumentos_invalidos(tab,pos,"verifica_k_linhas")
    if not (jog in (-1,1) and type(jog)==int and type(k)==int and k > 0):#Verificar se k tem de ter algum limite superior
        raise ValueError("verifica_k_linhas: argumentos invalidos")
    
    if obtem_valor(tab,pos) !=jog:
        return False

    if k == 1:
        return True
    
    coord_adj_jog=obtem_coordenadas_adjacentes_jogador(tab,pos,jog)

    coord_pos=pos_to_coord(tab,pos)
    while len(coord_adj_jog)>0:

        #A função trabalha com coordenadas, usando offsets diferentes para as linhas, colunas, diagonais e antidiagonais,
        #mas que são calculados da mesma maneira, com a fórmula para dx e dy

        coord_adj=coord_adj_jog[0]
        coord_adj_jog.remove(coord_adj)
        x_next,y_next=coord_adj

        x_prev,y_prev=coord_pos

        dx=x_next-x_prev
        dy=y_next-y_prev

        check_next=True
        check_prev=True
        count=2
        while (check_next or check_prev) and count<k:
            coord_next=(x_next+dx,y_next+dy)
            if eh_coordenada_valida(tab,coord_next) and check_next and obtem_valor_coord(tab,coord_next)==jog:
                count+=1
                x_next,y_next=coord_next
            else:
                check_next=False

            coord_prev=(x_prev-dx, y_prev-dy)
            if coord_prev in coord_adj_jog:
                coord_adj_jog.remove(coord_prev)

            if eh_coordenada_valida(tab,coord_prev) and check_prev and obtem_valor_coord(tab,coord_prev)==jog:
                count+=1
                x_prev,y_prev=coord_prev
            else:
                check_prev=False

        if count>=k:
            return True
    return False

def check_pos(tab,k,coord,counters):
    """Recebe um tabuleiro, um inteiro, k, correspondente a um número de peças consecutivas, um par de coordenadas,
       e dois contadores de peças consecutivas. Devolve uma lista que contém os contadores caso nenhum deles seja maior ou igual
       a k, e devolve uma lista que contém um booleano True e um inteiro correspondente ao jogador que chegou às k peças
       consecutivas

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        k (int) - número de peças consecutivas
        coord (tuplo(int,int)) - coordenadas
        counters (lista(int,int)) - contadores de peças consecutivas

    Devolve:
        list (int,int) - lista que contém os contadores atualizados
        list (bool,int) - lista que contém um booleano True, que indica que um jogador chegou a k peças consecutivas, e o inteiro
                          correspondente a esse jogador
    """
    res=counters
    valor_pos=obtem_valor_coord(tab,coord)
    if valor_pos==1:
        res[0]+=1
        res[1]=0
        if res[0]==k:
            return [True,1]
    elif valor_pos==-1:
        res[1]+=1
        res[0]=0
        if res[1]==k:
            return [True,-1]
    else:
        res[0],res[1]=0,0
    return res

def check_fim_jogo(tab,k,sim):
    """Recebe um tabuleiro, um inteiro, k, correspondente a um número de peças consecutivas, e um bool para identificar se o jogo
       a verificar é uma simulação ou não. Caso não seja uma simulação, verifica se o jogo terminou e devolve um bool. Caso seja,
       verifica se o jogo terminou e devolve uma lista que contém um bool e o inteiro correspondente ao jogador que ganhou, ou 0,
       caso o jogo não tenha acabado ou tenha acabado empatado

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        k (int) - número de peças consecutivas
        sim (bool) - indicador de simulação

    Devolve:
        bool - True se o jogo tiver acabado, False caso contrário
        list (bool,int) - lista que contém um booleano, True se o jogo tiver acabado, False caso contrário, e um inteiro correspondente
                          ao jogador vencedor, ou 0 caso ninguém tenha ganho
    """
    len_pos_livres=len(obtem_posicoes_livres(tab))

    if len_pos_livres>num_posicoes(tab)-k*2+1 :
        if not sim:
            return False
        return [False,0]
    
    dim_x, dim_y = obtem_dimensao(tab)
    
    #Se a matriz for quadrada, utiliza um método de verificação mais rápido, que só necessita de um for loop
    if dim_x==dim_y:
        if k<=max(dim_x,dim_y):

            for x in range(dim_x):
                count_jog_line,count_adv_line=0,0
                count_jog_col,count_adv_col=0,0
                count_jog_diag_d,count_adv_diag_d,count_jog_diag_l,count_adv_diag_l=0,0,0,0
                count_jog_adiag_d,count_adv_adiag_d,count_jog_adiag_l,count_adv_adiag_l=0,0,0,0
                for y in range (dim_y):
                    #Linhas
                    check=check_pos(tab,k,(x,y),[count_jog_line,count_adv_line])
                    if type(check[0])==bool and check[0] == True:
                        if not sim:
                            return True
                        return check 
                    count_jog_line,count_adv_line=check
                    
                    #Colunas
                    check=check_pos(tab,k,(y,x),[count_jog_col,count_adv_col])
                    if type(check[0])==bool and check[0] == True:
                        if not sim:
                            return True
                        return check 
                    count_jog_col,count_adv_col=check
                    
                    if k<= dim_x-x:
                        #Diagonal "esquerda"
                        if x+y<dim_y:
                            check=check_pos(tab,k,(y+x,y),[count_jog_diag_l,count_adv_diag_l])
                            if type(check[0])==bool and check[0] == True:
                                if not sim:
                                    return True
                                return check 
                            count_jog_diag_l,count_adv_diag_l=check

                        #Diagonal "direita"
                        if x+y<dim_y and x!=0:
                            check=check_pos(tab,k,(y,y+x),[count_jog_diag_d,count_adv_diag_d])
                            if type(check[0])==bool and check[0] == True:
                                if not sim:
                                    return True
                                return check 
                            count_jog_diag_d,count_adv_diag_d=check
                    
                    
                    if k<=x+1:
                        #antidiagonal "esquerda"
                        if x-y>=0:
                            check=check_pos(tab,k,(x-y,y),[count_jog_adiag_l,count_adv_adiag_l])
                            if type(check[0])==bool and check[0] == True:
                                if not sim:
                                    return True
                                return check 
                            count_jog_adiag_l,count_adv_adiag_l=check

                        #antidiagonal "direita"
                        
                        if x-y>=0 and x!=dim_x-1:
                            check=check_pos(tab,k,((dim_y-1)-y,(dim_x-1)-x+y),[count_jog_adiag_d,count_adv_adiag_d])
                            if type(check[0])==bool and check[0] == True:
                                if not sim:
                                    return True
                                return check 
                            count_jog_adiag_d,count_adv_adiag_d=check
        
        if len_pos_livres==0:
            if not sim:
                return True
            return [True,0]   
        
        if not sim:
            return False
        return [False,0]
    
    #Caso a matriz não seja quadrada, verifica todas as posições de cada jogador para uma linha com k peças
    pos_jog = set(obtem_posicoes_jogador(tab,1))
    if len(pos_jog)>=k:
        for pos in pos_jog:
            if verifica_k_linhas(tab,pos,1,k):
                if not sim:
                    return True
                return [True,1]
            
    pos_adv = set(obtem_posicoes_jogador(tab,-1))
    if len(pos_adv)>=k:
        for pos in pos_adv:
            if verifica_k_linhas(tab,pos,-1,k):
                if not sim:
                    return True
                return [True,-1]
    
    if not sim:
        return False
    return [False,0]

def eh_fim_jogo(tab,k):
    """Recebe um tabuleiro, um inteiro, k, correspondente a um número de peças consecutivas, e verifica se o tabuleiro corresponde a um jogo
       terminado

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        k (int) - número de peças consecutivas

    Devolve:
        bool - True se o jogo tiver acabado, False caso contrário
    
    Exceções:
        ValueError: Levantada caso tab não seja um tabuleiro válido ou caso k não seja um inteiro positivo
    """
    
    if not(eh_tabuleiro(tab)):
        raise ValueError("eh_fim_jogo: argumentos invalidos")

    if type(k)!=int or k<=0:
        raise ValueError("eh_fim_jogo: argumentos invalidos")
    
    return (check_fim_jogo(tab,k,False))

def escolhe_posicao_manual(tab):
    """Recebe um tabuleiro, pede input ao utilizador para fazer uma jogada numa posição livre, pedindo repetidamente caso o input
       não seja uma posição válida e livre, e devolve o tabuleiro com essa posição marcada.

    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro

    Devolve:
        tab (tuplo de tuplos) - tabuleiro
    
    Exceções:
        ValueError: Levantada caso tab não seja um tabuleiro válido
    """
    if not eh_tabuleiro(tab):
        raise ValueError("escolhe_posicao_manual: argumento invalido")
    
    while True:
        pos = (input("Turno do jogador. Escolha uma posicao livre: "))
        if not pos.isdigit():
            continue
        else:
            pos=eval(pos)
            if type(pos)==int and eh_posicao(pos) and eh_posicao_valida(tab,pos) and eh_posicao_livre(tab,pos):
                break
    return pos

def escolhe_posicao_auto(tab, jog, k, lvl):
    """Recebe um tabuleiro, um inteiro, k, correspondente a um número de peças consecutivas, um inteiro correspondente a um jogador
       e um nível de dificuldade, verifica a validade dos argumentos, escolhe uma posição para o jogador, de acordo com uma estratégia
       equivalente ao nível de dificuldade referido, e devolve essa posição
    
    Parâmetros:
        tab (tuplo de tuplos) - tabuleiro
        k (int) - número de peças consecutivas
        jog (int) - jogador, pode ser 1 ou -1
        lvl (str) - nível de dificuldade, pode ser fácil, normal ou difícil

    Devolve:
        int - posição a ser marcada
    
    Exceções:
        ValueError: Levantada caso tab não seja um tabuleiro válido, caso jog não seja um inteiro equivalente a -1 ou 1, 
        caso k não seja um inteiro positivo, caso o nível de dificuldade não seja uma string de entre "facil","normal" e "dificil"
        e caso o tabuleiro corresponda a um jogo já acabado
    """
    if not(eh_tabuleiro(tab) and jog in (-1,1) and type(jog)==int and lvl in ("facil","normal","dificil")):
        raise ValueError("escolhe_posicao_auto: argumentos invalidos")
    if type(k)!=int or k<=0 or eh_fim_jogo(tab,k):
        raise ValueError("escolhe_posicao_auto: argumentos invalidos")

    pos_livres_ordenadas= list(ordena_posicoes_tabuleiro(tab,obtem_posicoes_livres(tab)))
    pos_jog_ordenadas= list(ordena_posicoes_tabuleiro(tab,obtem_posicoes_jogador(tab,jog)))
    adv=jog*-1
    pos_adv_ordenadas= list(ordena_posicoes_tabuleiro(tab,obtem_posicoes_jogador(tab,adv)))
    
    if lvl=="facil":
        for pos_jog in pos_jog_ordenadas:
            pos_adj_jog=ordena_posicoes_tabuleiro(tab,obtem_posicoes_adjacentes(tab,pos_jog))
            for pos_adj in pos_adj_jog:
                if obtem_valor(tab,pos_adj)==0:
                    return pos_adj
        return pos_livres_ordenadas[0]

    elif lvl=="normal":
        if len(pos_jog_ordenadas) == 0 and len(pos_adv_ordenadas)==0:
            return pos_livres_ordenadas[0]

        for L in range(k,0,-1):
            if len(pos_jog_ordenadas)>=L-1:
                for pos_l in pos_livres_ordenadas:
                    for pos_j in pos_jog_ordenadas:
                        sim_tab=marca_posicao(tab,pos_l,jog)
                        if verifica_k_linhas(sim_tab,pos_j,jog,L) and verifica_k_linhas(sim_tab,pos_l,jog,L):
                            return pos_l
                        
            if len(pos_adv_ordenadas)>=L-1:        
                for pos_l in pos_livres_ordenadas:
                    for pos_adv in pos_adv_ordenadas:
                        sim_tab=marca_posicao(tab,pos_l,adv)
                        if verifica_k_linhas(sim_tab,pos_adv,adv,L) and verifica_k_linhas(sim_tab,pos_l,adv,L):
                            return pos_l

        return pos_livres_ordenadas[0]
    
    else:
        if len(pos_jog_ordenadas)>=k:
            for pos_j in pos_jog_ordenadas:
                for pos_l in pos_livres_ordenadas:
                    if verifica_k_linhas(marca_posicao(tab,pos_l,jog),pos_j,jog,k):
                        return pos_l
                    
        if len(pos_adv_ordenadas)>=k:   
            for pos_adv in pos_adv_ordenadas:
                for pos_l in pos_livres_ordenadas:
                    if verifica_k_linhas(marca_posicao(tab,pos_l,adv),pos_adv,adv,k):
                        return pos_l

        posicao_empate=0
        for pos_l in pos_livres_ordenadas:
            sim_tab=marca_posicao(tab,pos_l,jog)
            
            Turno_jogador=False
            fim_jogo=check_fim_jogo(sim_tab,k,True)
            while not fim_jogo[0]:
                if Turno_jogador:
                    sim_tab=marca_posicao(sim_tab,escolhe_posicao_auto(sim_tab,jog,k,"normal"),jog)
                    Turno_jogador=False
                else:
                    sim_tab=marca_posicao(sim_tab,escolhe_posicao_auto(sim_tab,adv,k,"normal"),adv)
                    Turno_jogador=True
                fim_jogo=check_fim_jogo(sim_tab,k,True)

            if fim_jogo[1]==jog:
                return pos_l
            
            elif fim_jogo[1]==0 and posicao_empate ==0:
                posicao_empate=pos_l

        return posicao_empate
            
def empty_tab(m,n):
    """Recebe dois inteiros positivos, m e n, e devolve um tabuleiro vazio com m linhas e n colunas
    
    Parâmetros:
        m(int) - número de linhas
        n(int) - número de colunas

    Devolve:
        tuplo(tuplo(int,int,...),tuplo(int,int,...),...) - tabuleiro vazio com m linhas e n colunas
    
    Exceções:
        ValueError: Levantada caso m e n não sejam inteiros positivos, atribui o erro à função "jogo_mnk", já que
        é a única função onde "empty_tab" é utilizada
    """
    
    if type(m)!= int or type(n)!= int or m<0 or n <0:
        raise ValueError("jogo_mnk: argumentos invalidos")
    
    tab=()
    line=()
    
    for i in range(n):
        line+=(0,)
    
    for i in range(m):
        tab+=(line,)
    
    return tab

def jogo_mnk(cfg,jog,lvl):
    """Recebe um tuplo, um inteiro correspondente a um jogador e um nível de dificuldade, verifica a validade dos argumentos, e corre um jogo
       entre o utilizador, que joga como o jogador "jog", e o computador de nível de dificuldade lvl, que jogo como o jogador "-jog".
       O tuplo cfg contém informações sobre a dimensão do tabuleiro onde o jogo é jogado e o número de peças consecutivas necessárias para
       ganhar. No final, devolve o inteiro correspondente ao jogador vencedor, ou 0 no caso de empate.
    
    Parâmetros:
        cfg (tuplo(int,int,int)) - tuplo com o número de linhas e colunas do tabuleiro de jogo, e o número de peças consecutivas necessárias 
                                   para ganhar.
        jog (int) - jogador, pode ser 1 ou -1
        lvl (str) - nível de dificuldade, pode ser fácil, normal ou difícil

    Devolve:
        int - jogador vencedor ou 0 no caso de empate
    
    Exceções:
        ValueError: Levantada caso cfg não seja um tuplo de 3 valores, caso jog não seja um inteiro equivalente a -1 ou 1, 
        caso k, equivalente ao 3º elemento de cfg, não seja um inteiro positivo menor ou igual à maior linha possível no tabuleiro,
        caso o nível de dificuldade não seja uma string de entre "facil","normal" e "dificil" e caso o tabuleiro criado não
        seja um tabuleiro válido
    """
    if not(type(cfg)==tuple and len(cfg)==3):
        raise ValueError("jogo_mnk: argumentos invalidos")

    tab = empty_tab(cfg[0],cfg[1])
    k=cfg[2]

    if not(eh_tabuleiro(tab) and jog in (-1,1) and type(jog)==int and lvl in ("facil","normal","dificil")):
        raise ValueError("jogo_mnk: argumentos invalidos")
    
    dim = obtem_dimensao(tab) 

    if type(k)!=int or k<=0 or k > max(dim[0],dim[1]):
        raise ValueError("jogo_mnk: argumentos invalidos")

    print("Bem-vindo ao JOGO MNK.")

    if jog==-1:
        print("O jogador joga com 'O'.")
        print(tabuleiro_para_str(tab))
        comp= 1
        Turno_jogador=False
    else:
        print("O jogador joga com 'X'.")
        print(tabuleiro_para_str(tab))
        comp = -1
        Turno_jogador=True
    
    while not eh_fim_jogo(tab,k):
        if Turno_jogador:
            tab=marca_posicao(tab,escolhe_posicao_manual(tab),jog)
            print(tabuleiro_para_str(tab))
            Turno_jogador=False
        else:
            print("Turno do computador ("+lvl+"):")
            tab=marca_posicao(tab,escolhe_posicao_auto(tab,comp,k,lvl),comp)
            print(tabuleiro_para_str(tab))
            Turno_jogador=True
    
    pos_jog=obtem_posicoes_jogador(tab,jog)
    for pos in pos_jog:
        if verifica_k_linhas(tab,pos,jog,k):
            print("VITORIA")
            return jog
    
    pos_comp=obtem_posicoes_jogador(tab,comp)
    for pos in pos_comp:
        if verifica_k_linhas(tab,pos,comp,k):
            print("DERROTA")
            return comp

    print("EMPATE")
    return 0
