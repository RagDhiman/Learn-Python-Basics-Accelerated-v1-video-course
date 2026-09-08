name = "Rag"
balance = 10.853

summary = "Hi {}, you have £{}!".format(name, balance)
summary1 = "Hi %s, you have £%s!" % (name, balance)

print(summary)
print(summary1)