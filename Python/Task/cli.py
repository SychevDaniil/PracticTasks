import argparse


def build_parser():
    parser = argparse.ArgumentParser(
        prog="inowise-cli",
        description="Утилита для работы с БД и отчётами"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # --- connect ---
    connect_parser = subparsers.add_parser(
        "connect",
        help="Проверка подключения к базе данных"
    )
    connect_parser.set_defaults(func=handle_connect)

    # --- import ---
    import_parser = subparsers.add_parser(
        "import",
        help="Импорт/парсинг данных и загрузка в БД"
    )
    import_parser.add_argument(
        "filename",
        help="Файл с данными для импорта"
    )
    import_parser.set_defaults(func=handle_import)

    # --- report ---
    report_parser = subparsers.add_parser(
        "report",
        help="Генерация отчёта"
    )
    report_parser.add_argument(
        "--type",
        choices=["summary", "detailed"],
        default="summary",
        help="Тип отчёта"
    )
    report_parser.set_defaults(func=handle_report)

    return parser


def handle_connect(args):
    print("Здесь будет логика проверки подключения к БД")


def handle_import(args):
    print(f"Здесь будет импорт из файла: {args.filename}")


def handle_report(args):
    print(f"Здесь будет генерация отчёта типа: {args.type}")


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
