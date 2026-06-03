import re

def parse_benefit(raw_text, coverage_text=None):
    """
    raw_text: string containing frequency info (e.g. 'Frequency: 2 Units, for 1 Calendar Year ...')
    coverage_text: optional string with coverage percent (e.g. '0% / 100%')

    Returns: string like "2/CY 100%"
    """

    # Extract frequency number and period
    freq_pattern = re.compile(r'Frequency:\s*(\d+)\s*Units?,\s*for\s*(\d+)\s*(Calendar Year|Year|CY|Months|Month)', re.I)
    freq_match = freq_pattern.search(raw_text)
    if freq_match:
        freq_num = freq_match.group(1)        # e.g. "2"
        freq_period_num = freq_match.group(2) # e.g. "1"
        freq_period = freq_match.group(3).upper()
        frequency = f"{freq_num}/{freq_period[:2]}"  # Example: "2/CY"
    else:
        frequency = ""

    # Extract coverage percent from coverage_text if provided, else try raw_text
    coverage = ""
    if coverage_text:
        coverage_match = re.search(r'(\d{1,3}%)', coverage_text)
        if coverage_match:
            coverage = coverage_match.group(1)
    else:
        coverage_match = re.search(r'(\d{1,3}%)', raw_text)
        if coverage_match:
            coverage = coverage_match.group(1)

    # Combine
    result = (frequency + " " + coverage).strip()
    return result
