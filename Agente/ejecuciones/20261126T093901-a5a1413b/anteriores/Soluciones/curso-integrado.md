---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261109T023633-adcdcd53
fuentes: ["Humano/Materias/Automatas/3..md", "Humano/Materias/Automatas/MAINt.pdf", "Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw.md", "Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones]
---
# Soluciones: abrir después de práctica y simulacro

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/automatas/Apuntes/curso-integrado|Apuntes]] · [[Humano/Estudio/automatas/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/automatas/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/automatas/Simulacros/curso-integrado|Simulacros]]

## Procedencia y rúbrica
Abrir después del intento. Las resoluciones G y M son explicaciones propuestas por IA a partir del paquete; las claves numeradas del libro son respuestas preexistentes, autoría no verificada, extraídas de su apéndice. No se declaran ejecutados los programas ni revisados visualmente los originales. Para las tareas guiadas: 0 sin desarrollo; 1 resultado sin justificación suficiente; 2 procedimiento mayormente correcto; 3 procedimiento correcto con condiciones y límites. Para el simulacro se aplica el reparto de puntos de cada pregunta.

## G1 y M1: data, type y Parser
`data TS1 = Single1 Station | Cons1 Station Time Time TS1` introduce alternativas y constructores; `type TS2 = ([(Station,Time,Time)],Station)` da un alias a una composición existente. Los ejemplos del manual permiten superar la restricción «primitivos» de la nota principal. `Parser s a=[s]→[(a,[s])]`: recibe símbolos s, produce cero o más parejas de resultado a y símbolos restantes. La lista vacía representa fracaso; los restos permiten composición secuencial. La nota no aporta el ejemplo prometido de generalización, por lo que no se identifica una intención más específica. [[Humano/Materias/Automatas/3.]]; [[Humano/Materias/Automatas/MAINt.pdf]] (pp.45–47,72).
Rúbrica: distinguir alias/constructores, explicar ambos parámetros y el resto; no llamar a [] resultado vacío exitoso.

## G2 y M2: operaciones
X* contiene ε y las secuencias finitas construidas con símbolos de X. Un alfabeto es finito; un lenguaje es subconjunto de T*; una frase pertenece a ese lenguaje. ∅ carece de frases; {ε} tiene una. L⁰={ε}; L*=⋃ₙ≥₀Lⁿ; L+=⋃ₙ≥₁Lⁿ. `{ε}L={εt|t∈L}={t|t∈L}=L`. La estrella sobre el conjunto de palabras puede producir una lista como [ab,aa]; la estrella del lenguaje concatena sus elementos y obtiene una palabra como abaa. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.12–15,163).
Para L={ab,aa,baa}, el apéndice acepta tres cadenas: abaabaaabaa, aaaabaaaa y baaaaabaa; rechaza baaaaabaaaab. Segmentaciones explicativas propuestas por IA: `ab|aa|baa|ab|aa`; `aa|aa|baa|aa`; `baa|aa|ab|aa`. En la rechazada, el prefijo obliga a comenzar por baa; después aa; después ab; luego aa; queda aab, que no puede descomponerse en palabras de L. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.15,163).
Rúbrica: dar definición y segmentaciones verificables; una lista de palabras y la cadena concatenada son objetos distintos.

## G3 y M3: palíndromos
P→ε|a|b|aPa|bPb; para espejos M→ε|aMa|bMb. Derivación abba: P⇒aPa⇒abPba⇒abba. Derivación baab: P⇒bPb⇒baPab⇒baab. Consistencia: los casos base son palíndromos y envolver con símbolos iguales preserva la propiedad. Completitud: por inducción en longitud, un palíndromo no básico tiene extremos iguales y centro más corto palíndromo; se aplica la regla correspondiente. Mir solo genera longitudes pares y representa ssᴿ. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.15–21,164).
AST preexistente: `data Pal=Pal1|Pal2|Pal3|Pal4 Pal|Pal5 Pal`; concreción: Pal1→"", Pal2→"a", Pal3→"b", Pal4 p→"a"++a2cPal p++"a", Pal5 p→"b"++a2cPal p++"b". Mir usa Mir1 vacío y Mir2/Mir3 para envolturas. [[Humano/Materias/Automatas/MAINt.pdf]] (p.165).
Rúbrica: comprobar casos pares e impares y ambas direcciones de la prueba; no aceptar los 00 deteriorados como parte de estos alfabetos sin aclaración.

## G4 y parte de M4: ambigüedad
Derivación izquierda de (ss)s: S⇒SS⇒SSS⇒sSS⇒ssS⇒sss, expandiendo en el segundo paso la primera S. Derivación izquierda de s(ss): S⇒SS⇒sS⇒sSS⇒ssS⇒sss. Sus árboles tienen distintas agrupaciones. La primera gramática genera una o más s; la segunda S→sS|ε también genera ε. Por tanto, no conservan exactamente el mismo lenguaje. Esta comparación evidencia la discrepancia de p.32 del manual. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.23–26,32).
Rúbrica: dos árboles o dos derivaciones izquierdas estructuralmente diferentes; indicar el testigo ε para la diferencia.

## G5 y resto de M4: transformaciones
Aplicando los esquemas del manual: A→aZ|d; Z→b|c. Para B→Bb|a, una forma resultante es B→a|aR; R→b|bR. Cada repetición añade una b y el caso sin repetición conserva a. En la revisión, bbCB y bbcB difieren en C/c: no puede justificarse el reemplazo sin una regla o explicación que no fue entregada. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.27–28); [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]].
Rúbrica: auxiliar nuevo, prefijo correcto, caso de cero repeticiones y ausencia de sustituciones silenciosas.

## G6 y M5: resultados y consumo
symbol reconoce un símbolo; succeed devuelve un éxito sin consumir; failp no devuelve éxitos. <|> concatena listas de éxitos; <*> aplica funciones resultantes del primer parser a valores del segundo, usando el resto intermedio; <$> transforma solo la componente semántica. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.47–53).
`many (symbol 'a') "aab" = [("aa","b"),("a","ab"),("","aab")]`.
`many (symbol 'a') "ab" = [("a","b"),("","ab")]`.
El orden comienza con la repetición más larga por la colocación de alternativas. Ninguna pareja tiene resto vacío, así que esas entradas completas no pertenecen a a*. La prueba completa puede escribirse como `test p s = not (null (filter (null . snd) (p s)))`. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.57–59,171–173).
Rúbrica: conservar todos los éxitos y su orden; no confundir éxito de prefijo con pertenencia completa.

## G7 y M6: álgebras y deforestación
Para Match l r y Empty: profundidad `(\l r -> max (1+l) r,0)`; ancho exterior `(\_ r -> 1+r,0)`; concreción `(\l r -> "("++l++")"++r,"")`. El primer hijo representa interior y el segundo continuación al mismo nivel. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.113–114).
AST+fold reutiliza parser y funciones sobre árboles; semántica directa puede evitar el árbol intermedio. La deforestación transforma el cálculo compuesto en uno sin esa estructura intermedia. Una única instancia Parens Int fija una interpretación; no permite otra instancia idéntica para ancho. Pasar un álgebra explícita permite ambas con el mismo tipo de resultado. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.114–115,133–136).
Rúbrica: no contar el interior como ancho exterior; explicar reutilización, estructura intermedia y elección de interpretación.

## G8 y M7: aceptación y subconjuntos
En M0, bac recorre S→A→B→C y agota la entrada en un final. En M1, después de b el conjunto es {A}; después de ba es {S,B}; después de bac es d(S,c)∪d(B,c)={S,C}. Como contiene C, bac se acepta. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.80–84).
Para cualquier AFN, d'(U,a)=⋃q∈U d(q,a), inicial Q₀ y finales los subconjuntos que intersectan F. Así {S,B} es un único estado del AFD de subconjuntos, aunque representa dos posibilidades del AFN. La aceptación exige terminar tras leer toda la palabra. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.87–89).
Rúbrica: conjuntos y unión correctos; no exigir que todas las ramas acepten.

## G9: viaje
Los pasos son especificar, analizar, transformar, elegir tipos, construir parser básico, insertar semántica y comprobar. Duraciones propuestas a partir de los horarios: 8:37→9:44 son 67 minutos; 9:49→10:15 son 26; 10:21→11:05 son 44; suma 137. Esperas: 5 y6, total11. El tiempo transcurrido total es 148 y coincide con 137+11. El manual da 137 y11 como resultados de referencia. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.69–77).
El scanner usa words y partiría Den Haag en dos componentes; no basta asumir que Station=Identifier reconoce nombres con espacios. Es una limitación observable al comparar ejemplo y código. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.69,74).
Rúbrica: separar viaje de espera y distinguir gramática pretendida de scanner implementado.

## G10 y M9: bombeo
Regular: asumir L={aⁿbⁿ} regular y tomar su n de bombeo. Elegir x=ε,y=aⁿ,z=bⁿ. Para toda y=uvw con |v|>0, existen p,q,r con u=a^p,v=a^q,w=a^r,p+q+r=n,q>0. Elegir i=2 produce a^(n+q)bⁿ, fuera de L. Se contradice la propiedad para toda partición admisible. Es la versión del manual, no una elección arbitraria de una sola partición conveniente. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.149–151).
LC: asumir T={aⁿbⁿcⁿ|n>0} LC. Para constantes c,d, elegir r positivo mayor que c y no menor que d y z=a^r b^r c^r. Para toda partición admisible, |vwx|≤d impide abarcar los tres bloques; |vx|>0 garantiza una eliminación efectiva. Con i=0 se reduce al menos un bloque y se conserva uno de longitud r, por lo que no hay tres cantidades iguales. La elección más estricta de r es **Propuesta de IA pendiente de contrastar** frente al r=max(c,d) impreso, para cubrir los bordes del umbral. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.153–154).
La nota del «sexto caso» solo permite afirmar que se invoca una restricción de tamaño d; no identifica qué caso se dibujó. [[Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw]].
Rúbrica: orden de cuantificadores, testigo válido, cobertura de todas las particiones y contradicción explícita; no usar bombeo satisfecho como prueba de pertenencia a una familia.

## M8: expresión regular
Lre((ε+bc)d)={d,bcd}. Aplicando la correspondencia de gramática regular puede proponerse S→d|bA; A→cB; B→d. La construcción particular es explicación de IA basada en el lenguaje calculado por el manual. + entre ER significa unión; el superíndice + de EBNF significa una o más repeticiones. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.34–35,94–98).
Rúbrica: generar ambas palabras y ninguna adicional; no introducir ε como frase final del lenguaje completo.

## M10: rep_min y auditoría de pila
El soporte Int→(Int,Tree) recibe el valor a colocar en hojas y sintetiza mínimo original junto al árbol reconstruido. Hoja i devuelve (i,Leaf m); nodo combina los mínimos de hijos y sus árboles. El componente mínimo no depende del reemplazo m; eso permite enlazar el mínimo global como argumento de reconstrucción bajo evaluación perezosa. No significa que una dependencia circular arbitraria termine. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.138–142).
Con el código impreso para 8-3 se emite Push8,Push3,Apply(-); después de los Push, 3 está arriba y8 debajo. execute usa op a b, de modo que calcula 3-8. El manual afirma equivalencia general con el evaluador; este seguimiento muestra el conflicto para una operación no conmutativa. **Propuesta de IA pendiente de contrastar:** cambiar execute a op b a manteniendo el orden de emisión, y reformular la relación entre ambientes de valores y ambientes de código antes de una prueba formal. La fuente aporta el listado original, no avala esa corrección. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.124–125).
Rúbrica: separar mínimo heredado/sintetizado y árbol; seguir el orden de pila; rotular la corrección como propuesta.

## Claves preexistentes del capítulo 2
Se conservan las respuestas entregadas, condensando desarrollos equivalentes; su presencia no implica validación.
2.2: {ε}. 2.3: la concatenación con ∅ no tiene pares de testigos; con {ε} conserva la palabra. 2.4: Lⁿ⁺¹=LⁿL y la identidad de concatenación justifica L⁰. 2.5: listas de elementos frente a concatenación de palabras. 2.6: S→ε|aS, o S→ε|XS y X→a|b. 2.7 y2.8: las gramáticas de G3. 2.9: P→ε|1P1|0P|P0. 2.10: S→ε|aSb|bSa|SS. 2.11: el inicial no es terminal. 2.12: {ε}. 2.13: ∅ por ausencia de salida terminal. 2.14: (ab)*. 2.15: todo lenguaje finito tiene una regla desde S por palabra; aquí S→ab|aa|baa. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.163–165).
2.18: L→BR; R→ε|,BR; B→0|1; esta clave usa comas pese al ; del enunciado. 2.19: {a^(2n)b^m|n,m≥0}; sustituir B→ε|bB. 2.20: Expr→Expr+Expr|Expr*Expr|Int. 2.21: Pal y concreción de G3; conteo de a con bases 0,1,0 y acciones +2 e identidad. Los valores dados son aPal1=Pal4(Pal5(Pal4 Pal1)), aPal2=Pal5(Pal4 Pal2), que concretan abaaba y baaab; esto ayuda a detectar el 00 tipográfico, sin equivaler a revisión visual. [[Humano/Materias/Automatas/MAINt.pdf]] (p.165).
2.22: Mir1 vacío, Mir2/Mir3 envuelven a/b; aMir1=Mir2(Mir3(Mir2 Mir1)), aMir2=Mir2(Mir3(Mir3 Mir1)); m2pMir reemplaza Mir1,Mir2,Mir3 por Pal1,Pal4,Pal5. 2.23: Even=Even1 Even|Even2 Odd|Even3; Odd=Odd1 Odd|Odd2 Even. Concreción añade 0 o1 al final; valor binario usa 2*x o2*x+1. Las salidas del apéndice son 00101→5 y01010→10. 2.24: BitList=List1 Bit Rest; Rest=Rest1|Rest2 Bit Rest; Bit=Bit1|Bit2. Concreción Bit1→0,Bit2→1 y Rest2 agrega coma. La concatenación recorre el resto de la primera lista y agrega todos los bits de la segunda; los ejemplos corresponden a 0,1,0 y0,0,1. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.165–166).
2.25: Digs→Dig*, Z→Sign?Nat, SoS→LoD*, LoD→Letter|Dig; las otras reglas se conservan. 2.26: L(G?)=L(G)∪{ε}. 2.27: intersección por conjunción de predicados; diferencia por pertenencia al primero y no al segundo. 2.28: L1 mediante S→ZC,Z→aZb|ε,C→c*; L2 mediante S→AZ,Z→bZc|ε,A→a*; intersección {aⁿbⁿcⁿ}, no LC según el capítulo9. 2.32: contraejemplo {aab,baa}, cerrado por reverso sin que sus palabras sean palíndromos. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.166–167).
2.36: {aⁿbⁿ}; simplificación S→aSb|ε. 2.39: S→A|ε,A→aAb|ab. 2.40: longitudes impares a^(2n+1); versiones A→aaA|a y A→Aaa|a. 2.41: ab*; versión X→aY,Y→bY|ε; versión sin vacía X→aY|a,Y→bY|b. 2.42: longitud≤2 con S→T|US,T→Xa|Ua,X→aS,U→S|YT,Y→SU; dos no terminales con S→aSa|Ua|US,U→S|SUaSa|SUUa. 2.43: S→1O,O→1O|0N,N→1*. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.167–168).
2.46: una derivación usa Predicate→Verb NounPhrase, con are como verbo y flying como adjetivo; otra usa Predicate→AuxVerb Verb Noun, con are auxiliar y flying verbo. Se conserva el punto de Sentence cuando se reconstruye la frase. 2.48: el apéndice propone S→()|S()|(S)|S(S)|[]|S[]|[S]|S[S] como no ambigua. 2.49: la clave ofrece una derivación con glifos dañados y la compara con E→E+T|T,T→T*F|F,F→0|1; no permite fijar con seguridad el renombramiento de todos los símbolos inusuales. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.168–169).
No hay claves entregadas para todos los números restantes: no se inventan respuestas preexistentes ni se presentan como resueltos.

## Claves preexistentes del capítulo 3
3.1: capital=satisfy(\s→'A'≤s && s≤'Z'). 3.2: symbol a=satisfy(==a). 3.3: epsilon=succeed(). 3.4: ambos lados aplicados a xs dan [(f a,xs)]. 3.5: Parser Char(String→String); sobre [] falla y sobre a:xs devuelve la función de anteponer a junto a xs. 3.6: Parser Char String si p devuelve String; combina 'a':r con cada resultado r de p sobre la cola. 3.7: pBool=const True<$>token "True" <|> const False<$>token "False". [[Humano/Materias/Automatas/MAINt.pdf]] (pp.169–170).
3.9: Pal2=Nil|Leafa|Leafb|Twoa Pal2|Twob Pal2; parser con bases ε,a,b y ramas a…a,b…b. palina reemplaza constructores por acciones: vacío0,a1,b0,envoltura a suma2,envoltura b identidad. 3.10: English conserva tipos para Sentence,Subject,Pred,Verb,AuxV,NounP,Adj,Noun y alternativas de predicado; el parser usa token para cada palabra. El listado no incorpora manejo explícito de espacios/punto, aunque la frase de prueba los contiene: no se declara verificado. [[Humano/Materias/Automatas/MAINt.pdf]] (p.170).
3.11: <|> se asocia a derecha por la forma de ++. 3.12: `(p <,> q) xs=[((x,y),zs)|(x,ys)←p xs,(y,zs)←q ys]`, tipo Parser s a→Parser s b→Parser s(a,b). 3.13: transformador o posprocesador. 3.14: <$> transforma resultados de parsers como map elementos de listas. 3.15: p<*>q=(\(f,y)→f y)<$>(p<,>q); p<,>q=(\x y→(x,y))<$>p<*>q. 3.16: f<$>p=succeed f<*>p. 3.17: f:Char→Parentheses→Char→Parentheses→Parentheses; open:Parser Char Char; f<$>open:Parser Char(Parentheses→Char→Parentheses→Parentheses); después de <*>parens queda Parser Char(Char→Parentheses→Parentheses). 3.18: asociación a izquierda. 3.19: test como G6. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.170–171).
3.20: para [], [("","")]; a,[("a",""),("","a")]; b,[("","b")]; ab y aab como G6/M5. 3.21: aaa produce consumos3,2,1,0 en ese orden. 3.23: psequence=foldr(\p q→(:)<$>p<*>q)(succeed[]); choice=foldr(<|>)failp. 3.24: token=psequence.map symbol. 3.26: natural con many1; integer con negate opcional por '-'; identifier con letra inicial y greedy de isAlphanum. El enunciado exige _, pero la clave no explicita que ese predicado lo incluya. 3.27: expr=chainr(chainl term(const(:-:)<$>symbol '-'))(const(:+:)<$>symbol '+'); además de asociatividad, esta disposición establece niveles diferentes para + y-. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.171–173).
3.28: las demostraciones usan `(f<$>p)xs=map(cross(f,id))(p xs)`, composición de cross, distribución de map sobre composición,++ yconcat; para <*> se desarrolla la lista de combinaciones con mc. 3.29: pPal usa Pal1/2/3 para ε/a/b y Pal4/5 para envolturas. 3.30: pMir usa Mir1 y envolturas Mir2/3. 3.31: pBitList=List1<$>pBit<*>pRest; pBit distingue0/1; pRest reconoce coma,bit,resto oε. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.174–176).
3.32: se conserva la clave fixed que suma parte entera y fracción opcional, y fractpart que pliega por división entre10; están pendientes sus tipos y tratamiento del signo señalados en Observaciones. 3.33: float multiplica mantisa por10^exponente; para exponente negativo usa el recíproco. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.176–177).

## Claves preexistentes del capítulo 4
4.1: FloatLiteral tiene cuatro constructores correspondientes a las cuatro alternativas concretas; los opcionales se representan por cadenas vacías; exponentPart concatena indicador y entero con signo. 4.2: la parte entera acumula10*a+b, la fracción pliega `(a+b)/10`, el exponente devuelve entero con signo y las cuatro acciones calculan respectivamente (entero+fracción)*10^e, fracción*10^e o entero*10^e. Se ignora el sufijo. 4.3: mismo esquema de parser, sustituyendo acciones por f,f1,… y valores predeterminados por parámetros adecuados. Se preserva la distinción entre esquema sin completar y código ejecutable. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.177–179).

## Claves preexistentes del capítulo 6
6.1: LNTreeAlgebra a b x=(a→x,x→b→x→x); el fold aplica leaf al dato de hoja y node a resultados izquierdo/derecho y etiqueta intermedia. 6.2: height usa (\u v→1+max u v,const0); flatten ((++),\x→[x]); máximo (max,id); camino corto (\u v→1+min u v,const0); map f (Bin,Leaf.f); replace usa soporte función para aplicar el mismo reemplazo a cada hoja. 6.3: allPaths antepone Left/Right a los caminos de cada hijo y concatena; una hoja produce [[]]. path2Value usa soporte [Direction]→a, elige hijo por la primera dirección y exige camino agotado en hoja; falla para caminos inválidos. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.179–180).
6.4: Resist=Resist:|:Resist|Resist:*:Resist|BasicR Float; álgebra de tres acciones; result usa paralelo uv/(u+v),serie u+v y base id. Las condiciones numéricas excepcionales no están desarrolladas en la fuente. 6.5: isSum y vars se conservan con la ambigüedad ya registrada; vars concatena usos y añade nombre declarado en Def, por lo que no es una lista exclusiva de variables libres. 6.6: der es diferenciación simbólica; en producto/cociente necesita las subexpresiones originales además de sus derivadas. Para Exp con Plus,Sub,Con,Idf, el soporte String→Exp permite derivar composicionalmente: constantes0, variable1 si coincide y0 si no, suma/resta de derivadas. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.180–182).
6.7: PalAlgebra p=(p,p,p,p→p,p→p); foldPal reemplaza sus cinco constructores; a2cPal y aCountPal usan las álgebras de 2.21; pfoldPal inserta directamente esas acciones en el parser. 6.8: MirAlgebra m=(m,m→m,m→m), concreción con vacío y envolturas, conversión con (Pal1,Pal4,Pal5), parser fusionado correspondiente. 6.9: EvenAlgebra e o=((e→e,o→e,e),(o→o,e→o)); dos folds mutuamente recursivos; concreción agrega0/1 al final y valoración usa2*x/2*x+1. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.182–183).
6.10: BitListAlgebra l r b=(b→r→l,(r,b→r→r),(b,b)); fold recorre List1,Rest1/2,Bit1/2; concreción concatena primer bit,resto y comas; pfoldBitList inserta el álgebra sin AST intermedio. 6.11: tipos separados Block,Rest,Stat,Decl,Use,Nest; x;(y;Y);X se representa por bloque con declaración x, bloque anidado que declara/usa y, y uso final de x. El álgebra tiene un componente por constructor; a2cBlock reinserta ';' y paréntesis. El apéndice entregado no proporciona checkBlock terminado. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.183–185).

## Claves preexistentes del capítulo 8
8.1: height con hoja0 y nodo1+max; frontAtLevel devuelve [i] en hoja si h=0 y[] en otro caso; nodo concatena resultados a h-1 cuando h>0. Se combina altura y función de consulta mediante tuple para soporte (Int,Int→[Int]); luego se fusiona a Int→(Int,[Int]) y se realimenta la altura. 8.2: sustituye max por min para buscar la menor profundidad de hoja; conserva la consulta por nivel y las cuatro versiones. Los '=' impresos en condiciones se registran como problema de transcripción/código, sin ejecutarlos. 8.3 y8.4 no tienen solución suministrada en el apéndice. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.185–187).

## Claves preexistentes del capítulo 9
9.1: usar longitud n², región bombeable inicial de n letras, crecimiento q con0<q≤n y n²<n²+q<(n+1)². 9.2: tomar aⁿb^(n+1), bombear una región bⁿ y eliminar un segmento no vacío: deja de haber más b que a. 9.3: tomar aⁿb^(2n), bombear bⁿ con i=2 y superar2n. 9.4: tomar a⁶b^(n+4)aⁿ y bombear la cola con i=6; n+5q>n+4 para q≥1. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.188–189).
9.5: longitud k², k=max(c,d), incremento positivo q+s≤d; se sitúa entre cuadrados consecutivos. Deben ajustarse los bordes del umbral como se indicó en G10. 9.6: elegir primo k>max(c,d); con incremento q+s>0 e i=k+1 la nueva longitud es k(1+q+s), compuesta. 9.7: testigo a^k b^k a^k b^k y bombeo i=0 en ventana de longitud≤d; el apéndice distingue ventana en un bloque o cruzando frontera y afirma que la copia deja de ser posible. Su razonamiento comprimido requiere verificar los casos de frontera, no solo citar «dos bloques quedan iguales». [[Humano/Materias/Automatas/MAINt.pdf]] (pp.189–190).
Los ejercicios9.8–9.12 no traen clave en el apéndice entregado. El banco original permanece como trabajo abierto; esta entrega no afirma haberlo resuelto completo.

## Límites de revisión
Las soluciones anteriores cubren todas las preguntas creadas G1–G10 y M1–M10 y registran las claves preexistentes disponibles; no convierten los ejercicios sin clave en ejercicios resueltos. Permanecen pendientes los dibujos incompletos, enunciados dañados, ejemplos sin contexto y propuestas de corrección. La evaluación humana debe distinguir resultado generado, texto extraído y solución validada.

## Fuentes registradas

- [[Humano/Materias/Automatas/3.]]
- [[Humano/Materias/Automatas/MAINt.pdf]]
- [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]
- [[Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
