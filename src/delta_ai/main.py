import math

class algos:
    @staticmethod
    def sigmoid(x: float) -> float:
        return 1 / (1 + math.exp(-x))


class training:
    @staticmethod
    def neuron(vals: list[float], weights : list[float], bias: float) -> float:
        out : float = 0.0

        for i in range(len(vals)):
            out += vals[i] * weights[i]
        
        out += bias
        out = algos.sigmoid(out)

        return out

    @staticmethod
    def neurnet(net: list[list[list[list[float]]]], strinps : list[float]) -> list[float]:
        vals : list[float] = []
        for i in range(len(net)):
            for j in range(len(net[i])):
                for g in range(len(net[i])):
                  if len(vals) < g:
                    vals.append(0.0)
                  elif len(vals) > g:
                    while len(vals) > g:  
                      vals.pop(len(vals) - len(net[i]))

                if i == 0:
                    vals[j] = training.neuron(strinps, net[i][j][0], net[i][j][1][0])
                if i > 0:
                    vals[j] = training.neuron(vals, net[i][j][0], net[i][j][1][0])

        return vals