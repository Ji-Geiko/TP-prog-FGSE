import click


@click.command()
@click.argument("file")
@click.option("--sep", default="tab", help="separateur du fichier csv")
def main(file, sep):
    print("file", file)
    print("sep:", sep)


if __name__ == "__main__":
    main()
