import uvicorn

from shared.fault_engine.cli import (
    build_fault_parser,
    fault_options_from_arguments,
)

from app.main import create_app


def build_parser():
    return build_fault_parser("Run the Internal Data API.")


def main() -> None:
    parser = build_parser()
    arguments = parser.parse_args()

    try:
        application = create_app(
            fault_mode=arguments.fault_mode,
            fault_options=fault_options_from_arguments(arguments),
        )
    except ValueError as error:
        parser.error(str(error))

    uvicorn.run(application, host=arguments.host, port=arguments.port)


if __name__ == "__main__":
    main()
