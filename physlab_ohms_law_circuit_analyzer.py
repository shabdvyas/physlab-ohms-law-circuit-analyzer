def analyse(resistors,voltage,mode):
    if mode=="series": req=sum(resistors)
    else: req=1/sum(1/r for r in resistors)
    current=voltage/req
    print(f"{mode} {resistors} ohm on {voltage} V: Req={req:.1f} ohm total current {current:.2f} A power {voltage*current:.1f} W")
    if mode=="series":
        for r in resistors: print(f"  {r} ohm drops {current*r:.1f} V")
    else:
        for r in resistors: print(f"  {r} ohm branch draws {voltage/r:.2f} A")
def main():
    analyse([10,20,30],12,"series"); analyse([10,20,30],12,"parallel"); analyse([100,100],9,"parallel")
if __name__=="__main__": main()
