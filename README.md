# LP-III Practicals — Ubuntu-ready pack

## Contents
- `daa/`: Fibonacci, Huffman, Fractional Knapsack, 0/1 Knapsack, N-Queens
- `ml/`: Uber fare prediction, Bank churn neural-network classifier, Gradient Descent,
  KNN diabetes, K-Means + Hierarchical clustering
- `solidity/`: Bank, Student, Employee smart contracts
- `requirements.txt`: Python dependencies

## 1. Ubuntu setup

Open Terminal and run:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
mkdir -p ~/LP-III
cd ~/LP-III
```

Extract this ZIP into `~/LP-III`, then:

```bash
cd ~/LP-III/LP_III_Ubuntu_Practicals
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Activate the environment in every new terminal before running Python scripts:

```bash
cd ~/LP-III/LP_III_Ubuntu_Practicals
source .venv/bin/activate
```

## 2. Run DAA programs

```bash
python daa/01_fibonacci.py
python daa/02_huffman.py
python daa/03_fractional_knapsack.py
python daa/04_01_knapsack.py
python daa/05_n_queens.py
```

## 3. Run ML programs

Download the datasets from the Kaggle links in your practical chit and place the CSV files in the `datasets/` folder. Create it with:

```bash
mkdir -p datasets
```

Expected filenames:
- `datasets/uber.csv` — Uber Fares dataset
- `datasets/Churn_Modelling.csv` — Bank Customer Churn dataset
- `datasets/diabetes.csv` — Diabetes dataset
- `datasets/sales_data_sample.csv` — Sales dataset

Run:

```bash
python ml/06_uber_fare_prediction.py datasets/uber.csv
python ml/07_bank_churn_nn.py datasets/Churn_Modelling.csv
python ml/08_gradient_descent.py
python ml/09_knn_diabetes.py datasets/diabetes.csv
python ml/10_sales_clustering.py datasets/sales_data_sample.csv
```

If your CSV has a different filename, pass its actual path as the command-line argument.
The scripts print evaluation results. Plot-based scripts save PNG charts in the current directory.

## 4. Solidity smart contracts

The simplest practical-exam workflow is Remix IDE:
1. Open https://remix.ethereum.org in Firefox/Chrome.
2. Create a file with the matching `.sol` filename from `solidity/`.
3. Paste the code.
4. In Solidity Compiler, select compiler version `0.8.20` or a compatible 0.8.x version and compile.
5. In Deploy & Run, select `Injected Provider - MetaMask`.
6. Connect MetaMask to the Sepolia test network and deploy.
7. Use the contract interface to call functions. For payable `deposit`, enter an ETH amount in the Value box and select `ether`.

For a local Ubuntu-only compiler check, install Node.js/npm and use `npx solc`:

```bash
sudo apt install -y nodejs npm
npx solc@0.8.20 --bin solidity/BankAccount.sol
npx solc@0.8.20 --bin solidity/StudentData.sol
npx solc@0.8.20 --bin solidity/EmployeeDetails.sol
```

Compiling locally does not deploy a contract. Use Remix + MetaMask for the test-network deployment and gas observation.

## 5. MetaMask activity

1. Install MetaMask from its official browser-extension listing. Create a wallet and securely store the Secret Recovery Phrase offline. Never share it.
2. Switch the network to Sepolia testnet (enable test networks in MetaMask settings if needed).
3. Copy your Sepolia account address.
4. Obtain Sepolia test ETH from a reputable Sepolia faucet. Test ETH has no real monetary value. Never use your real wallet's recovery phrase on a faucet.
5. In MetaMask, choose Send, paste the recipient's Sepolia address, enter a small test-ETH amount, review the estimated gas fee, and confirm.
6. Open Activity / the transaction details and note the transaction hash, gas used, gas price, and total fee.
7. Confirm the transaction on a Sepolia block explorer such as https://sepolia.etherscan.io/.

Do not send real ETH for this practical. Use only testnet ETH.
