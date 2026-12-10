if __name__ == "__main__":
    consumption = float(input("Расход электроэнергии, кВт·ч: "))

    if consumption <= 250:
        payment = 7 * consumption
    elif consumption <= 300:
        payment = 250 * 7 + (consumption - 250) * 17
    else:
        payment = 250 * 7 + 50 * 17 + (consumption - 300) * 20

    print(f"Общая плата: {payment:.2f} руб.")
