# Author- Merin Benny
''' Question - Programming Task: Modulo Prime Self-Replication:

*5. a.) Implement and test a 1D Cellular automaton. The neighborhood consists of

the cell and its left neighbor. Each cell is in one of p states {0, 1, … , p-1}. The rule

says a cell’s new state is the sum of the states of cells in its neighborhood modulo p.

Illustrate for primes p=2, 5, 11 that the automaton replicates an initial

configuration. Optional extra credit problems (which could be developed further for a project) :

** b.) Change the neighborhood to be radius 1 (the cell itself, its left and right

neighbors). Does the replication behavior still work?   '''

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
                cellular_automation_model_new[i]=(cellular_automation_model_old[i]+cellular_automation_model_old[size_of_grid-1]+cellular_automation_model_old[i+1])% p
            elif(i == size_of_grid - 1):
                cellular_automation_model_new[i]=(cellular_automation_model_old[i]+cellular_automation_model_old[i-1]+cellular_automation_model_old[0])% p
            else:
                cellular_automation_model_new[i]=(cellular_automation_model_old[i]+cellular_automation_model_old[i-1]+cellular_automation_model_old[i+1])% p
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
    export(storage,f"ca_prime_{p}b.rle")
    