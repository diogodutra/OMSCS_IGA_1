from dc.select import Select
import math

def KthQuantiles(S: list[int], k: int) -> list[int]:
    if k > len(S): return S
    # assuming k and len(S) are both powers of 2
    x = int(math.log2(k))
    return KthQuantiles_rec(S, k, x, 1)[:-1]


def KthQuantiles_rec(S: list[int], k: int, x: int, m:int) -> list[int]:
    if m > x:
        return [max(S)]
    else:
        _len = len(S)
        half_len = _len // 2
        median = Select(S, half_len, 0, _len - 1)

        SL = [None] * half_len
        SR = [None] * half_len
        i = 0
        j = 0
        for s in range(_len):
            if (j >= half_len) or ((i < half_len) and (S[s] < median)):
                SL[i] = S[s]
                i += 1
            else:
                SR[j] = S[s]
                j += 1

        new_m = m + 1
        return KthQuantiles_rec(SL, k, x, new_m) + KthQuantiles_rec(SR, k, x, new_m)


# Citations:
# Faraz Fazli	ffazli@gatech.edu
# Saniya Khan	skhan460@gatech.edu
# Abdelrahman Abdelgawad	aabdelgawad@gatech.edu
# Aninda Halder	ahalder31@gatech.edu
# Aaron Julian Miller	amiller376@gatech.edu
# Scott Cosgun	scosgun@gatech.edu
# Aritra Paul	apaul306@gatech.edu
# Adrian Chamorro	achamorro6@gatech.edu
# Allen Cao	acao67@gatech.edu
# Ghada Jerfel	gjerfel3@gatech.edu
# Alexander Jiang	ajiang63@gatech.edu
# Felipe Oliveira	foliveira8@gatech.edu
# Celine Tran	ctan62@gatech.edu
# Tyler Durkin	tyler@gatech.edu
# Shirley	shu328@gatech.edu
# Henry McIntyre	henrym@gatech.edu
# Juan Rodriguez	jrodriguez93@gatech.edu
# Jacob Bleth	jbleth3@gatech.edu
# Eric Wardner	ewardner3@gatech.edu
# David Lee	dlee809@gatech.edu
# Jon Chan	jchan99@gatech.edu
# Vignesh Sinha	vsinha41@gatech.edu
# Anthony Hou	ahou9@gatech.edu
# Jungyoon Woo	jwoo80@gatech.edu
# Oliver Dobon	odobon3@gatech.edu
# Darien Nouri	dnouri3@gatech.edu