document.querySelector('#dateForm').addEventListener('submit', (event) => {
    event.preventDefault();
    get_dates();
    // submitID();
})

async function get_dates() {
    await submitDates();
    // hyper_link();
}


function submitDates() {
    const dateFrom = document.querySelector('#dateFrom').value;
    const dateTo = document.querySelector('#dateTo').value;
    // document.getElementById('displayResult').innerText = dateFrom + ' ' + dateTo;
    return fetch('/searchdate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
            searchFrom: dateFrom,
            searchTo: dateTo 
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data)
        document.getElementById('displayResult').innerHTML = data.result;
        changeDates();
        idToLink();
    })
    .catch(error => {
        console.error('Error:', error);
    });
}
function changeDates() {
    const table = document.querySelector('.dataframe');
    const targetHeader = "Date";
    const headers = Array.from(table.rows[0].cells);

    const colIndex = headers.findIndex(
        (th) => th.textContent.trim() === targetHeader
    );

    if (colIndex !== -1) {
        for (let i = 1; i < table.rows.length; i++) {
            const cell = table.rows[i].cells[colIndex];
            if (cell) {
                const dateOnly = cell.textContent.split('T');
                cell.textContent = dateOnly[0];
            }
        }
    } else {
      console.warn(`Header "${targetHeader}" not found.`);
      document.getElementById('displayResult').innerHTML = 'No Site Activities'

    }
}

function idToLink(){
    const firstColumnCells = document.querySelectorAll('table tbody tr td:first-child');
    firstColumnCells.forEach(cell => {
        const text = cell.textContent.trim();
        // Wrap the existing text inside an anchor tag
        const link = document.createElement('a');
        link.href = `/key?id=${encodeURIComponent(text)}`;
        link.style.color = 'inherit';
        link.textContent = text;

        cell.replaceChildren(link);
    });
}

/*learn error handling here*/




