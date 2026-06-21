import csv
import io
from typing import List
from typing import Dict


class CSVExporter:
    """
    CSV export utility.
    """

    CSV_HEADERS = [
        "Business Name",
        "Classification",
        "Address",
        "Email",
        "Phone",
        "Website",
        "Latitude",
        "Longitude",
        "Search Date"
    ]

    @staticmethod
    def sanitize_csv_value(value):
        """
        Prevent CSV Injection attacks.

        Excel formulas can begin with:
        = + - @

        Prefix with apostrophe.
        """

        if value is None:
            return ""

        value = str(value)

        if value.startswith(
            ("=", "+", "-", "@")
        ):
            return "'" + value

        return value

    @classmethod
    def generate_csv(
        cls,
        businesses: List[Dict]
    ) -> str:
        """
        Generate CSV text.
        """

        output = io.StringIO()

        writer = csv.writer(
            output,
            quoting=csv.QUOTE_MINIMAL
        )

        writer.writerow(
            cls.CSV_HEADERS
        )

        for business in businesses:

            writer.writerow(
                [
                    cls.sanitize_csv_value(
                        business.get(
                            "business_name"
                        )
                    ),

                    cls.sanitize_csv_value(
                        business.get(
                            "classification"
                        )
                    ),

                    cls.sanitize_csv_value(
                        business.get(
                            "address"
                        )
                    ),

                    cls.sanitize_csv_value(
                        business.get(
                            "email"
                        )
                    ),

                    cls.sanitize_csv_value(
                        business.get(
                            "phone"
                        )
                    ),

                    cls.sanitize_csv_value(
                        business.get(
                            "website"
                        )
                    ),

                    business.get(
                        "latitude"
                    ),

                    business.get(
                        "longitude"
                    ),

                    cls.sanitize_csv_value(
                        business.get(
                            "searched_at"
                        )
                    )
                ]
            )

        return output.getvalue()