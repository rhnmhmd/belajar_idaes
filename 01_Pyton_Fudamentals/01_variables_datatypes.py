#Belajar mandiri 11:17 16/12/2026_rhn

#variabel
power_output = 235
ambient_temperature = 30
gas_pressure = 40
heat_rate = 2500

#Nama variabel tidak boleh diawali angka.
#Tidak boleh mengandung spasi.
#Tanda minus - merupakan operator pengurangan.

#data types
#integer=bilangan bulat tanpa anga desimal
number_of_units = 14
operating_hours = 8500

#float=bilangan yang memiliki angka desimal
ambient_temperature = 30.5
efficiency = 98.75
heat_rate = 2494.34

#string=teks ato kumpulan karakter
unit_name = "GT 3.1"
plant_name = "PLTGU Priok"
fuel_type = "Natural Gas"

#boolean=hanya memiliki nilai benar/salah
is_operating = True
is_overhaul = False

#Display all variables
print("===== PLTGU OPERATING DATA =====")

print("Plant Name:", plant_name)
print("Unit Name:", unit_name)
print("Fuel Type:", fuel_type)

print("Number of Units:", number_of_units)
print("Operating Hours:", operating_hours)

print("Power Output:", power_output, "MW")
print("Ambient Temperature:", ambient_temperature, "°C")
print("Heat Rate:", heat_rate, "kcal/kWh")
print("Efficiency:", efficiency, "%")

print("Is Operating:", is_operating)
print("Is Overhaul:", is_overhaul)

# Check data types
print("\n===== DATA TYPES =====")

print("number_of_units:", type(number_of_units))
print("power_output:", type(power_output))
print("plant_name:", type(plant_name))
print("is_operating:", type(is_operating))