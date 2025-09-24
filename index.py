import matplotlib.pyplot as plt

a = float(input("Enter value for a: "))
b = float(input("Enter value for b: "))
c = float(input("Enter value for c: "))
d = float(input("Enter value for d: "))

X = [a, b, c, d]
y = [0, 1, 1, 0]

print("\nMembership Values:")
for i in range(len(X)):
    print(f"X = {X[i]:.2f} → μ = {y[i]}")

plt.plot(X, y, 'o-', color='orange')
plt.title("Trapezoidal Membership Function")
plt.xlabel("X")
plt.ylabel("Membership Value")
plt.grid(True)

for i in range(len(X)):
    plt.text(X[i], y[i] + 0.05, f'μ={y[i]}', ha='center')

plt.show()
