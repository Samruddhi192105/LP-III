// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Bank {

    uint public balance;

    // Deposit ETH
    function deposit() public payable {
        balance += msg.value;
    }

    // Withdraw ETH
    function withdraw(uint amount) public {
        require(amount <= balance, "Insufficient balance");

        balance -= amount;

        (bool success, ) = payable(msg.sender).call{value: amount}("");
        require(success, "Transfer failed");
    }

    // Display balance
    function showBalance() public view returns(uint) {
        return balance;
    }
}