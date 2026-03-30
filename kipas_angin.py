# Import library 
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Membat variabel fuzzy
suhu = ctrl.Antecedent(np.arange(0, 41), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101), 'kecepatan')

# Himpunan fuzzy untuk suhu
suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['Sedang'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['Panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])

# Himpunan fuzzy untuk kelembapan
kelembapan['Kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['Normal'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['Lembap'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])

# Himpunan fuzzy untuk kecepatan kipas
kecepatan['Lambat'] = fuzz.trimf(kecepatan.universe, [0, 0, 40])
kecepatan['Sedang'] = fuzz.trimf(kecepatan.universe, [20, 50, 80])
kecepatan['Cepat'] = fuzz.trimf(kecepatan.universe, [60, 100, 100])

# menampilkan grafik himpunan fuzzy
suhu.view()
kelembapan.view()
kecepatan.view()
input("Tekan ENTER untuk melanjutkan")

# membuat aturan fuzzy
aturan1 = ctrl.Rule(suhu['Dingin'] & kelembapan['Kering'], kecepatan['Lambat'])
aturan2 = ctrl.Rule(suhu['Sedang'] | kelembapan['Normal'], kecepatan['Sedang'])
aturan3 = ctrl.Rule(suhu['Panas'] | kelembapan['Lembap'], kecepatan['Cepat'])

# membuat inference engine dan sistem fuzzy
engine = ctrl.ControlSystem([aturan1, aturan2, aturan3])
system = ctrl.ControlSystemSimulation(engine)
system.input['suhu'] = 30
system.input['kelembapan'] = 70

# Perhitungan fuzzy
system.compute()

# menampilkan output dan grafik
print(system.output['kecepatan'])
kecepatan.view(sim=system)