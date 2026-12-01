
import json
import importlib
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

RESULTS_DIR = (
    PROJECT_ROOT
    / "student1-first-fit"
    / "results"
)

FIRST_FIT_RESULT = RESULTS_DIR / "first_fit_results.json"


def run_first_fit():
    """Execute First Fit and save its placement results."""

    module = importlib.import_module(
        "student1-first-fit.first_fit"
    )

    result = module.run_first_fit()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    FIRST_FIT_RESULT.write_text(
        json.dumps(result, indent=4),
        encoding="utf-8"
    )

    print("\n========== FIRST FIT ==========")

    for assignment in result["assignments"]:
        print(
            f'{assignment["service"]:15} '
            f'-> {assignment["worker"]}'
        )

    if result["unplaced"]:
        print("\nUnplaced:", result["unplaced"])
    else:
        print("\nUnplaced: None")

    print("\n========== METRICS ==========")

    for name, value in result["metrics"].items():
        print(f"{name}: {value}")

    print(f"\nResults saved: {FIRST_FIT_RESULT}")

    return result


def deploy_first_fit():
    """Deploy containers using the saved First Fit assignments."""

    module = importlib.import_module(
        "student1-first-fit.deploy"
    )

    module.deploy_services()


def start_controller():
    """Main controller menu."""

    while True:
        print("\n===================================")
        print(" MICROservice PLACEMENT CONTROLLER")
        print("===================================")
        print("1. Run First Fit algorithm")
        print("2. Deploy First Fit containers")
        print("3. Run First Fit and deploy")
        print("4. Exit")

        choice = input("\nChoose an option (1-4): ").strip()

        try:
            if choice == "1":
                run_first_fit()

            elif choice == "2":
                if not FIRST_FIT_RESULT.exists():
                    print(
                        "\nNo placement results found. "
                        "Run First Fit first."
                    )
                else:
                    deploy_first_fit()

            elif choice == "3":
                run_first_fit()

                confirmation = input(
                    "\nDeploy the five containers? (y/n): "
                ).strip().lower()

                if confirmation == "y":
                    deploy_first_fit()
                else:
                    print("\nDeployment skipped.")

            elif choice == "4":
                print("\nController stopped.")
                break

            else:
                print("\nInvalid choice. Select 1, 2, 3 or 4.")

        except Exception as error:
            print(f"\nOperation failed: {error}")
