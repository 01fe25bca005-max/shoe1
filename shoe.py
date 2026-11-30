import sys

shoes = sys.argv[1]
clothes = sys.argv[2]   
smartphone = sys.argv[3]
smartwatch = sys.argv[4]
bluetooth_speaker = sys.argv[5]
total = int(shoes) + int(clothes) + int(smartphone) + int(smartwatch) + int(speaker)

print("\n----- Shopping Bill -----")
print("Shoes:", shoes)
print("Clothes:", clothes)
print("Smartphone:", smartphone)
print("Smartwatch:", smartwatch)
print("Bluetooth Speaker:", bluetooth_speaker)

print("Total Amount:", total)