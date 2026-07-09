def example():
    file = open('example.txt', 'a')
    for i in range(10):
        file.write(str(i) + '\n')
        if i % 2 == 0:
            # Problème !!! -> je ne close pas le fichier ouvert !!!
            break

    file.close()


def example2():
    # With va close automatiquement le fichier.
    with open('example.txt', 'a') as file:
        for i in range(10):
            file.write(str(i) + '\n')
            if i % 2 == 0:
                break