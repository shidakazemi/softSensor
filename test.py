from html.parser import HTMLParser

# Define a custom HTML parser to extract table data
class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_table = False
        self.in_row = False
        self.in_cell = False
        self.current_row = []
        self.data = []

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            for attr in attrs:
                if attr[0] == "class" and "w80" in attr[1]:
                    self.in_table = True
        if self.in_table and tag == "tr":
            self.in_row = True
            self.current_row = []
        if self.in_row and tag == "td":
            self.in_cell = True

    def handle_data(self, data):
        if self.in_cell:
            self.current_row.append(data.strip())

    def handle_endtag(self, tag):
        if self.in_table and tag == "td":
            self.in_cell = False
        if self.in_table and tag == "tr":
            self.in_row = False
            if self.current_row:  # Avoid empty rows
                self.data.append(self.current_row)
        if self.in_table and tag == "table":
            self.in_table = False

# Sample HTML content
html_content = """
<table class="w80">
      <thead>
        <tr>
          <td class="header center border" colspan="100">Transient Scenario</td>
        </tr>
        <tr>
          <td class="header center border"></td>
          <td class="header center border">MRS 6366</td>
          <td class="header center border">MRS 8609</td>
          <td class="header center border">MRS 6297</td>
          <td class="header center border">MRS 6343</td>
          <td class="header center border">MRS 6281</td>
          <td class="header center border">MRS 7345</td>
        </tr>
        <tr>
          <td class="header center border">Time</td>
          <td class="header center border">FLMX</td>
          <td class="header center border">FLMX</td>
          <td class="header center border">FLMX</td>
          <td class="header center border">FLMX</td>
          <td class="header center border">FLMX</td>
          <td class="header center border">FLMX</td>
        </tr>
        <tr>
          <td class="header center border">hours</td>
          <td class="header center border">Tonn/h</td>
          <td class="header center border">Tonn/h</td>
          <td class="header center border">Tonn/h</td>
          <td class="header center border">Tonn/h</td>
          <td class="header center border">Tonn/h</td>
          <td class="header center border">Tonn/h</td>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="center border">0.000</td>
          <td class="center border">0.0010</td>
          <td class="center border">0.2700</td>
          <td class="center border">0.3037</td>
          <td class="center border">0.3425</td>
          <td class="center border">0.0012</td>
          <td class="center border">0.5954</td>
        </tr>
        <tr>
          <td class="center border">1.000</td>
          <td class="center border">0.0000</td>
          <td class="center border">0.0572</td>
          <td class="center border">0.3742</td>
          <td class="center border">0.1578</td>
          <td class="center border">0.0017</td>
          <td class="center border">0.3608</td>
        </tr>
        <tr>
          <td class="center border">2.000</td>
          <td class="center border">0.0002</td>
          <td class="center border">0.3468</td>
          <td class="center border">0.3499</td>
          <td class="center border">0.2783</td>
          <td class="center border">0.0010</td>
          <td class="center border">0.6897</td>
        </tr>
        <tr>
          <td class="center border">3.000</td>
          <td class="center border">0.0001</td>
          <td class="center border">0.0294</td>
          <td class="center border">0.3460</td>
          <td class="center border">0.4817</td>
          <td class="center border">0.0016</td>
          <td class="center border">0.3552</td>
        </tr>
        <tr>
          <td class="center border">4.000</td>
          <td class="center border">0.0002</td>
          <td class="center border">0.0468</td>
          <td class="center border">0.0242</td>
          <td class="center border">0.2297</td>
          <td class="center border">0.0017</td>
          <td class="center border">0.2783</td>
        </tr>
        <tr>
          <td class="center border">5.000</td>
          <td class="center border">0.0005</td>
          <td class="center border">0.0511</td>
          <td class="center border">0.1937</td>
          <td class="center border">0.0419</td>
          <td class="center border">0.0007</td>
          <td class="center border">0.6762</td>
        </tr>
        <tr>
          <td class="center border">6.000</td>
          <td class="center border">0.0003</td>
          <td class="center border">0.0739</td>
          <td class="center border">0.3512</td>
          <td class="center border">0.1757</td>
          <td class="center border">0.0012</td>
          <td class="center border">0.0405</td>
        </tr>
        <tr>
          <td class="center border">7.000</td>
          <td class="center border">0.0010</td>
          <td class="center border">0.1199</td>
          <td class="center border">0.0781</td>
          <td class="center border">0.2502</td>
          <td class="center border">0.0008</td>
          <td class="center border">0.6835</td>
        </tr>
      </tbody>
    </table>
"""

# Parse the HTML
parser = TableParser()
parser.feed(html_content)

# Print the extracted data
for row in parser.data:
    print(row)