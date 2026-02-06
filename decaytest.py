import radioactivedecay as rd

if __name__ == "__main__":
    # Define initial inventory and decay
    F18_t0 = rd.Inventory({'F-18': 262700000.0000000}, units='Bq')  # Initial amount of F-18
    F18_t1 = F18_t0.decay(3686.0, 's')

    print(F18_t1.activities('Bq'))
    # F18_t0.plot(1, 'd', yunits='Bq')
