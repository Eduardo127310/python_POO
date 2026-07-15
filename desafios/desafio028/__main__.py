from thermostat import *
def main():
  t=Thermostat()
  try:
    t.temperature = 22.5
  except Exception as e:
     print(f"Houve um problema: {e}")
  print(f"A temperatura atual é de {t.temperature}")
     


if __name__  == "__main__":
    main()
    
