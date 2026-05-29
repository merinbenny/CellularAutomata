#Author- Merin Benny
'''***7. a). Add noise to the 1D- or 2D- modulo prime self-replication CAs. Replace a cell’s state with very low probability, e.g. 0.0001, randomly. ).

b). Assess whether Darwinian evolution is occurring. Are all the criteria met?'''
import random
def automata(p):
    size_of_grid=20
    steps=10
    initial =[1,1]
    cellular_automation_model=initial+[0]*(size_of_grid-len(initial))
    memory=[]
    memory.append(cellular_automation_model.copy())
    for _ in range(steps):
        cellular_automation_model_old= cellular_automation_model.copy()
        cellular_automation_model_new= [0]*size_of_grid
        for i in range(len(cellular_automation_model)):

            if(i==0):
                cellular_automation_model_new[i]=(cellular_automation_model_old[i]+cellular_automation_model_old[size_of_grid-1])% p
            else:    
                cellular_automation_model_new[i]=(cellular_automation_model_old[i]+cellular_automation_model_old[i-1])% p
            if random.random() < 0.0001:
                print(random)
                cellular_automation_model_new[i] = random.randint(0, p - 1)
        print  (cellular_automation_model_new)
        cellular_automation_model=cellular_automation_model_new
        memory.append(cellular_automation_model.copy())
    return memory

def export(storage, filename):

    height_grid = len(storage)
    width_grid = len(storage[0])

    with open(filename, "w") as f:
        f.write(f"x={width_grid},y={height_grid}\n")

        for r in storage:

            line = ""
            count = 1

            for i in range(1, len(r)):

                if r[i] == r[i - 1]:
                    count = count + 1

                else:

                    if r[i - 1] == 0:
                        symbol = "b"
                    else:
                        symbol = "o"

                    line = line + str(count) + symbol
                    count = 1


            if r[-1] == 0:
                symbol = "b"
            else:
                symbol = "o"

            line = line + str(count) + symbol

            f.write(line + "$\n")

        f.write("!\n")


prime_input=[2,5,11]


for p in prime_input:
    print("Prime=",p)
    storage=automata(p)
    export(storage,f"ca_prime_{p}7a.rle")