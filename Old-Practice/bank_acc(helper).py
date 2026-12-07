from bank_acc import *

Ali = BankAccount(1000, "Ali")
sara = BankAccount(1500, "sara")

Ali.getBalance()
sara.getBalance()

Ali.deposit(500)

Ali.withraw(10000)

Ali.withraw(100)


Mina = IntrestRewardAccount(1000, "Mina")
Mina.getBalance()
Mina.deposit(100)

Kian = Savingacc(1500, "Kian")
Kian.transfer(1000, Ali)
