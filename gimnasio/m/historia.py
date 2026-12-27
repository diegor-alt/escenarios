# historia.py: el orden de las escenas de cada historia (HIST=1 «El último», HIST=2 «Te elijo a ti», HIST=3 «Algo estable»)
P=lambda x:('parche',x)
ORDEN={'1':[('h1','p1'),('h1','p2'),('h1','p3'),('h1','p4'),P('s02'),('h1','p6'),P('s04'),('h1','p8a'),('h1','p8b'),('h1','p8c'),P('s05'),P('s06'),P('s07'),('h1','p12'),('h1','p13'),P('s08'),('h1','p15')],
 '2':[('h2','q1'),P('s09'),P('s10'),P('s11'),('h2','q5'),('h2','q6'),('h2','q7'),('h2','q8'),('h2','q9'),P('s12'),('h2','q11'),('h2','q12'),('h2','q13'),('h2','q14')],
 '3':[('n1','e%02d'%k) for k in range(1,11)]+[('n2','e%02d'%k) for k in range(11,22)]}
