document.addEventListener('DOMContentLoaded', async () => {
    const id = new URLSearchParams(window.location.search).get('id');
    if (!id) {
        console.log('No System Baseline searched for')
        return;
    }

    await submitIDtest(id);
    await submitIDisf(id);
    document.querySelector('#sybl').value = id
});

document.querySelector('#syblForm').addEventListener('submit', (event) => {
    event.preventDefault();
    get_activity(event.submitter.value);
    // submitID();
})

async function get_activity(action) {
    if (action == 'search') {
        const sybl = document.querySelector('#sybl').value;
        await submitIDtest(sybl);
        await submitIDisf(sybl);
        // document.getElementById('displayResult').textContent = 'Some test cases'
    }
    else if (action == 'all'){
        // const testID = document.querySelector('#testID').value;
        await syblOverview();
        // document.getElementById('displayResult').textContent = 'All test cases'
    }
    // hyper_link();
}


function submitIDtest(sybl) {
    // const siteID = document.querySelector('#siteID').value;
    // document.getElementById('displayResult').innerText = dateFrom + ' ' + dateTo;
    return fetch('/searchsybl', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            sybl: sybl
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data)
        document.getElementById('displayResult').innerHTML = data.result;
        changeDates();
        idToLink();
        testToLink();
    })
    .catch(error => {
        console.error('Error:', error);
    });
}

function submitIDisf(sybl) {
    // const siteID = document.querySelector('#siteID').value;
    // document.getElementById('displayResult').innerText = dateFrom + ' ' + dateTo;
    return fetch('/searchsyblisf', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            sybl: sybl
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data)

        document.getElementById('displayResult').insertAdjacentHTML("beforeend", data.result);
        changeDates();
        // idToLink();
        // testToLink();
    })
    .catch(error => {
        console.error('Error:', error);
    });
}


function changeDates() {
    const tables = document.querySelectorAll('.dataframe');
    const targetHeader = "Date";
    let targetHeaderFound = false;

    tables.forEach((table) => {
        if (table.rows.length === 0) {
            return;
        }

        const headers = Array.from(table.rows[0].cells);
        const colIndex = headers.findIndex(
            (th) => th.textContent.trim() === targetHeader
        );

        if (colIndex !== -1) {
            targetHeaderFound = true;

            for (let i = 1; i < table.rows.length; i++) {
                const cell = table.rows[i].cells[colIndex];
                if (cell) {
                    const dateOnly = cell.textContent.split('T');
                    cell.textContent = dateOnly[0];
                }
            }
        } else {
            console.warn(`Header "${targetHeader}" not found in a table.`);
        }
    });

    if (!targetHeaderFound) {
        document.getElementById('displayResult').innerHTML =
            'No Site Activities or Invalid System Baseline';
    }
}


function syblOverview() {
    // const siteID = document.querySelector('#siteID').value;
    // document.getElementById('displayResult').innerText = dateFrom + ' ' + dateTo;
    return fetch('/searchallsybl', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            sybl: 'all'
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data)
        
        document.getElementById('displayResult').innerHTML = data.result;
        syblToLink();
        // changeDates();
        // idToLink();
        // noMedia();
        // linkTag();
        
    })
    .catch(error => {
        console.error('Error:', error);
    });
}

function linkTag() {
    const rows = document.querySelectorAll('table tbody tr')

    rows.forEach(row => {
    // Select the second cell (index 1, as JavaScript is 0-indexed)
    const secondCell = row.cells[1];
    secondCell.classList.add('second-cell')
    
        if (secondCell) {
            // Get the plain text URL from the cell
            const url = secondCell.textContent.trim();
            
            new_url = change_link(url);
            // new_url = 'testing';
            secondCell.innerHTML  = `<a href="${url}" target="_blank">${url}</a>`;
            
            // if (new_url != url) {
            //     // Rewrite innerHTML as a hyperlink
            //     secondCell.innerHTML = `<img src="${new_url}">`;
            // }
            // else {
            //     secondCell.innerHTML  = `<a href="${url}" target="_blank">${url}</a>`;
            // }
        }
        // const links = document.querySelectorAll('a');

        // links.forEach((a_tag, index) => {
        //     a_tag.textContent = `Photo ${index + 1}`;
        // });
    });
}



function idToLink(){
    const fourthColumnCells = document.querySelectorAll('table tbody tr td:nth-child(4)');
    fourthColumnCells.forEach(cell => {
        const text = cell.textContent.trim();
        // Wrap the existing text inside an anchor tag
        const link = document.createElement('a');
        link.href = `/key?id=${encodeURIComponent(text)}`;
        link.style.color = 'inherit';
        link.textContent = text;

        cell.replaceChildren(link);
    });
}

function syblToLink(){
    const firstColumnCells = document.querySelectorAll('table tbody tr td:first-child');
    firstColumnCells.forEach(cell => {
        const text = cell.textContent.trim();
        // Wrap the existing text inside an anchor tag
        const link = document.createElement('a');
        link.href = `/sybl?id=${encodeURIComponent(text)}`;
        link.style.color = 'inherit';
        link.textContent = text;

        cell.replaceChildren(link);
    });
}

function testToLink(){
    const firstColumnCells = document.querySelectorAll('table tbody tr td:nth-child(2)');
    firstColumnCells.forEach(cell => {
        const text = cell.textContent.trim();
        // Wrap the existing text inside an anchor tag
        const link = document.createElement('a');
        link.href = `/test?id=${encodeURIComponent(text)}`;
        link.style.color = 'inherit';
        link.textContent = text;

        cell.replaceChildren(link);
    });
}


