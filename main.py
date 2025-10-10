from generator.generator import Generator

def main():
    values = []
    values.append(1)
    values.append(2)
    values.append(3)
    values.append(4)
    values.append(5)

    generator = Generator(values,2,4)

    generator.generate_random_value()
    generator.generate_random_value()
    generator.generate_random_value()
    generator.generate_random_value()
    generator.generate_random_value()
    generator.generate_random_value()
    generator.generate_random_value()
    generator.generate_random_value()
    generator.generate_random_value()
    generator.generate_random_value()
    generator.generate_random_value()

if __name__ == "__main__":
    main()
