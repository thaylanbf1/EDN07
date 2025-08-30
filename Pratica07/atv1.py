import re
import statistics

arquivoLog = r"C:\Users\thayl\OneDrive\Documentos\EDN\Pratica07\log.txt"
tempos = []

with open(arquivoLog, "r") as f:
    for linha in f:
        match = re.search(r"tempo:\s*([\d.]+)", linha)
        if match:
            tempos.append(float(match.group(1)))

if tempos:
    media = statistics.mean(tempos)
    desvio = statistics.pstdev(tempos)

    print(f"Média do tempo de execução: {media:.2f}")
    print(f"Desvio padrão: {desvio:.2f}")
else:
    print("Nenhum tempo encontrado no log.")
