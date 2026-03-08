namespace QuantumEA {
    open Microsoft.Quantum.Intrinsic;
    open Microsoft.Quantum.Measurement;
    open Microsoft.Quantum.Canon;
    open Microsoft.Quantum.Math;

    operation GenerateIndividual(bias : Double) : Result[] {
        // Array for the results
        mutable results = [];
        for _ in 1..2198 {
            // Append next random result to the array
            results += CreateEntangledSet(bias);
        }
        return results
    }

    operation CreateEntangledSet(bias : Double) : Result[] {
        use qubits = Qubit[6];
        mutable results : Result[] = [Zero, size = 6];

        // Step 1: Initialize with bias
        for i in 0 .. 5 {
            Ry(2.0 * ArcSin(Sqrt(bias)), qubits[i]);
        }

        // Step 2: Add entanglement
        for i in 0 .. 4 {
            use decide = Qubit();
            H(decide);
            let outcome = M(decide);
            if (outcome == One) {
                CNOT(qubits[i], qubits[i + 1]);
            }
            Reset(decide);
        }

        // Step 3: Measure all qubits
        for i in 0 .. 5 {
            set results w/= i <- M(qubits[i]);
        }

        ResetAll(qubits);
        return results;
    }
}