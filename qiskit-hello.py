from qiskit import QuantumCircuit
from qiskit_aer.primitives import SamplerV2

# Build a 2 qubit bell state
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

# Run on local Aer simulator
sampler = SamplerV2()
job = sampler.run([qc], shots=1024)
result = job.result()

# Get classical outcome counts
counts = result[0].data.meas.get_counts()
print("Measurement Count:", counts)

# Draw new circuit
print(qc.draw())

# Build a 2 qubit bell state, this time with diffrent position
qc2 = QuantumCircuit(2)
qc2.h(0)
qc2.cx(0,1)
qc2.x(1)
qc2.measure_all()

# Run on local Aer simulator
sampler2 = SamplerV2()
job2 = sampler2.run([qc2], shots=1024)
result2 = job2.result()

#Result
print("Next Measurement Count", result2[0].data.meas.get_counts())
print(qc2.draw())