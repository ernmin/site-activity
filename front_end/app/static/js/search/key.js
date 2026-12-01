document.addEventListener('DOMContentLoaded', () => {
    const id = new URLSearchParams(window.location.search).get('id');
    if (!id) {
        console.log('No ID')
        return;
    }

    submitID(id);
    document.querySelector('#siteID').value = id
});

document.querySelector('#keyForm').addEventListener('submit', (event) => {
    event.preventDefault();
    get_activity(event.submitter.value);
    // submitID();
})

async function get_activity(action) {
    if (action == 'search') {
        const siteID = document.querySelector('#siteID').value;
        await submitID(siteID);
    }
    else if (action == 'media'){
        const siteID = document.querySelector('#siteID').value;
        await submitIDMedia(siteID);
        // document.getElementById('displayResult').textContent = 'Insert Media'
    }
    // hyper_link();
}


function submitID(siteID) {
    // const siteID = document.querySelector('#siteID').value;
    // document.getElementById('displayResult').innerText = dateFrom + ' ' + dateTo;
    return fetch('/searchkey', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            siteID: siteID
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data)
        document.getElementById('displayResult').innerHTML = data.result;
        changeDates();
    })
    .catch(error => {
        console.error('Error:', error);
    });
}

function changeDates() {
    const table = document.querySelector('.dataframe');
    const targetHeader = "Date";
    const dateRow = table && Array.from(table.rows).find(
        (row) => row.cells[0] && row.cells[0].textContent.trim() === targetHeader
    );

    if (dateRow) {
        for (let i = 1; i < dateRow.cells.length; i++) {
            const cell = dateRow.cells[i];
            cell.textContent = cell.textContent.trim().split('T')[0];
        }
    } else {
        console.warn(`Row "${targetHeader}" not found.`);
        document.getElementById('displayResult').innerHTML = 'No Site Activities';
    }
}


function submitIDMedia(siteID) {
    // const siteID = document.querySelector('#siteID').value;
    // document.getElementById('displayResult').innerText = dateFrom + ' ' + dateTo;
    return fetch('/searchmedia', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            siteID: siteID
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data)
        document.getElementById('displayResult').innerHTML = data.result;
        // Should be a table of links
        // document.getElementById('displayResult').textContent = data.test;
        
    })
    .catch(error => {
        console.error('Error:', error);
    });
}

/*learn error handling here*/




