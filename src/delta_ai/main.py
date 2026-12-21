import math

class algos:
    @staticmethod
    def sigmoid(x: float) -> float:
        return 1 / (1 + math.exp(-x))


class training:
    @staticmethod
    def neuron(vals: list[list[float]]) -> float:
        values: list[float] = []
        weights: list[float] = []
        biases: list[float] = []
        out = 0.0

        for i in range(len(vals)):
            values.append(vals[i][0])
            weights.append(vals[i][1])
            biases.append(vals[i][2])

        for i in range(len(values)):
            out += (values[i] * weights[i]) + biases[i]
            out = algos.sigmoid(out)
            

        return out

    @staticmethod
    def neurnet(net: list[list[float]]) -> None:
        pass