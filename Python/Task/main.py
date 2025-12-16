import logging
from models import db_works
from reports import report
from loader import dow_parser, stud_parser, room_parser
from models.config import DATA_DIR, OUTPUT_DIR, DB_HOST, DB_PORT, DB_USER, DB_PASS, DB_NAME, \
                        SCHEMA, FILE_NAME_STUD, FILE_NAME_ROOMS, QUERIES, ROOM_PATH, STUD_PATH


def main():
    #parser = cli.build_parser()
    #args = parser.parse_args()
    #args.func(args)

    logging.basicConfig(level=logging.INFO, filename="logs/py_log.log", filemode="w",
                        format="%(asctime)s %(levelname)s %(message)s")
    # Импорт файлов
    logging.info("Программа запущена")
    loader = dow_parser.Loader()
    # 1. скачиваем файлы
    logging.info("Скачиваем файл студентов")

    loader.download_file(
        url = STUD_PATH,
        file_name = FILE_NAME_STUD
    )
    logging.info("Скачиваем файл аудиторий")
    loader.download_file(
        url = ROOM_PATH,
        file_name=FILE_NAME_ROOMS
    )
    # 2. парсим JSON
    students = stud_parser.StudentsLoader(DATA_DIR).load(FILE_NAME_STUD)
    rooms = room_parser.RoomsLoader(DATA_DIR).load(FILE_NAME_ROOMS)

    # загрузка соединения
    db_conn = db_works.PostgresConnection(DB_HOST, DB_PORT, DB_USER, DB_PASS, DB_NAME)

    # Создание БД
    data_base = db_works.Database(db_conn, SCHEMA)
    data_base.create_schem()
    data_base.create_rooms_table()
    data_base.create_stud_table()

    data_base.insert_rooms_table(rooms)
    data_base.insert_stud_table(students)

    sel1 = data_base.select_queries(QUERIES["Select_count_rooms"])

    # создаем репорты
    rep = report.Report(OUTPUT_DIR)
    rep.export(sel1, "Report1", "xml")
    rep.export(sel1, "Report2", "json")

    logging.info("Программа прекратила работу")


if __name__ == "__main__":
    main()
