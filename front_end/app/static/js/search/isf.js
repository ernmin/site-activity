document.addEventListener('DOMContentLoaded', () => {
    const id = new URLSearchParams(window.location.search).get('id');
    if (!id) {
        console.log('No ISF searched for')
        return;
    }

    submitID(id);
    document.querySelector('#isf').value = id
});

document.querySelector('#isfForm').addEventListener('submit', (event) => {
    event.preventDefault();
    get_activity(event.submitter.value);
    // submitID();
})

async function get_activity(action) {
    if (action == 'search') {
        const isf = document.querySelector('#isf').value;
        await submitID(isf);
        // document.getElementById('displayResult').textContent = 'Some test cases'
    }
    else if (action == 'all'){
        // const testID = document.querySelector('#testID').value;
        await isfAll();
        // document.getElementById('displayResult').textContent = 'All test cases'
    }

    // else if (action == 'overview'){
    //     await isfOverview();
    // }
    // hyper_link();
}

// function isfOverview() {
//     // const siteID = document.querySelector('#siteID').value;
//     // document.getElementById('displayResult').innerText = dateFrom + ' ' + dateTo;
//     return fetch('/searchoverviewisf', {
//         method: 'POST',
//         headers: { 'Content-Type': 'application/json' },
//         body: JSON.stringify({
//             isf: 'overview'
//         })
//     })
//     .then(response => response.json())
//     .then(data => {
//         console.log(data)
        
//         document.getElementById('displayResult').innerHTML = data.result;
//         // isfToLink();
//         // changeDates();
//         // idToLink();
//         // syblToLink()
//         // noMedia();
//         // linkTag();

//         // Should be a table of links
//         // document.getElementById('displayResult').textContent = data.test;
        
//     })
//     .catch(error => {
//         console.error('Error:', error);
//     });
// }

function isfAll() {
    // const siteID = document.querySelector('#siteID').value;
    // document.getElementById('displayResult').innerText = dateFrom + ' ' + dateTo;
    return fetch('/searchallisf', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            isf: 'all'
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data)
        
        document.getElementById('displayResult').innerHTML = data.result;
        isfToLink();
        changeDates();
        idToLink();
        syblToLink()
        // noMedia();
        // linkTag();

        // Should be a table of links
        // document.getElementById('displayResult').textContent = data.test;
        
    })
    .catch(error => {
        console.error('Error:', error);
    });
}

function submitID(isf) {
    // const siteID = document.querySelector('#siteID').value;
    // document.getElementById('displayResult').innerText = dateFrom + ' ' + dateTo;
    return fetch('/searchisf', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            isf: isf
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data)
        document.getElementById('displayResult').innerHTML = data.result;
        changeDates();
        idToLink();
        syblToLink()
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
      document.getElementById('displayResult').innerHTML = 'No Site Activities or Invalid ISF'

    }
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


/*learn error handling here*/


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

function isfToLink(){
    const firstColumnCells = document.querySelectorAll('table tbody tr td:first-child');
    firstColumnCells.forEach(cell => {
        const text = cell.textContent.trim();
        // Wrap the existing text inside an anchor tag
        const link = document.createElement('a');
        link.href = `/isf?id=${encodeURIComponent(text)}`;
        link.style.color = 'inherit';
        link.textContent = text;

        cell.replaceChildren(link);
    });
}

function syblToLink(){
    const firstColumnCells = document.querySelectorAll('table tbody tr td:nth-child(3)');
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

