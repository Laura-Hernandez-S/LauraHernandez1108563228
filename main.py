def calculate_operations(
    first_number: float, second_number: float
) -> tuple[float, float, float, float | None]:
    division = first_number / second_number if second_number != 0 else None
    return (
        first_number + second_number,
        first_number - second_number,
        first_number * second_number,
        division,
    )


def main() -> None:
    first_number = float(input("Ingresa el primer número: "))
    second_number = float(input("Ingresa el segundo número: "))

    addition, subtraction, multiplication, division = calculate_operations(
        first_number, second_number
    )

    print(f"Suma: {addition:g}")
    print(f"Resta: {subtraction:g}")
    print(f"Multiplicación: {multiplication:g}")
    if division is None:
        print("División: no es posible dividir entre cero")
    else:
        print(f"División: {division:g}")
    print("Gracias por usar la calculadora")


if __name__ == "__main__":
    main()
