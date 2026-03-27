import os

def fix_fees():
    with open('frontend/templates/fees.html', 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Replace search input with a select tag
    search_html = """            <div class="form-group search-dropdown">
              <label class="form-label">Select Student</label>
              <select id="studentSelect" class="form-control" onchange="loadStudentData()">
                <option value="">-- Loading Students --</option>
              </select>
            </div>"""
    
    # We replace the original search block
    old_search = """            <div class="form-group search-dropdown">
              <label class="form-label">Search Student</label>
              <input type="text" class="form-control" placeholder="Type Admission No or Name..." value="ADM-0042">
            </div>"""
    
    content = content.replace(old_search, search_html)
    
    # Change amount due to be editable and add IDs to all inputs
    old_form = """                  <div class="form-group">
                    <label class="form-label">Fee Type</label>
                    <select class="form-control"><option>Monthly Tuition</option><option>Transport</option></select>
                  </div>
                  <div class="form-group">
                    <label class="form-label">Date</label>
                    <input type="date" class="form-control" value="2024-11-15">
                  </div>
                  <div class="form-group">
                    <label class="form-label">Amount Due</label>
                    <input type="number" class="form-control" value="4500" disabled>
                  </div>
                  <div class="form-group">
                    <label class="form-label">Amount Paying <span style="color:var(--danger)">*</span></label>
                    <input type="number" class="form-control" value="4500">
                  </div>
                  <div class="form-group">
                    <label class="form-label">Payment Method</label>
                    <select class="form-control"><option>Cash</option><option>Bank Transfer</option></select>
                  </div>
                  <div class="form-group">
                    <label class="form-label">Receipt No</label>
                    <input type="text" class="form-control" value="SMS-20241115-0042" disabled>
                    <div class="form-hint">Auto-generated</div>
                  </div>
                </div>
                <div class="form-group">
                  <label class="form-label">Notes (Optional)</label>
                  <textarea class="form-control" rows="2" placeholder="Any additional information..."></textarea>
                </div>"""
                
    new_form = """                  <div class="form-group">
                    <label class="form-label">Fee Type</label>
                    <select id="feeType" class="form-control"><option value="Monthly Tuition">Monthly Tuition</option><option value="Transport">Transport</option></select>
                  </div>
                  <div class="form-group">
                    <label class="form-label">Due Date</label>
                    <input type="date" id="dueDate" class="form-control" value="2024-11-15">
                  </div>
                  <div class="form-group">
                    <label class="form-label">Amount Due</label>
                    <input type="number" id="amountDue" class="form-control" value="4500">
                  </div>
                  <div class="form-group">
                    <label class="form-label">Amount Paying <span style="color:var(--danger)">*</span></label>
                    <input type="number" id="amountPaid" class="form-control" value="4500">
                  </div>
                  <div class="form-group">
                    <label class="form-label">Payment Method</label>
                    <select id="paymentMethod" class="form-control"><option value="Cash">Cash</option><option value="Bank Transfer">Bank Transfer</option></select>
                  </div>
                  <div class="form-group">
                    <label class="form-label">Receipt No</label>
                    <input type="text" id="receiptNo" class="form-control" placeholder="Auto-generated on save" disabled>
                    <div class="form-hint">Auto-generated</div>
                  </div>
                </div>
                <div class="form-group">
                  <label class="form-label">Notes (Optional)</label>
                  <textarea id="notes" class="form-control" rows="2" placeholder="Any additional information..."></textarea>
                </div>"""
                
    content = content.replace(old_form, new_form)
    
    # Add an ID to the tbody of history to update it dynamically
    old_tbody = """                <tbody>
                  <tr><td>15 Oct 2024</td><td>Tuition</td><td>Rs 4,500</td><td><span class="badge badge-paid">Paid</span></td></tr>
                  <tr><td>15 Sep 2024</td><td>Tuition</td><td>Rs 4,500</td><td><span class="badge badge-paid">Paid</span></td></tr>
                </tbody>"""
    new_tbody = """                <tbody id="historyTable">
                  <tr><td colspan="4">Select a student...</td></tr>
                </tbody>"""
    content = content.replace(old_tbody, new_tbody)
    
    # Update buttons
    old_buttons = """                  <button class="btn btn-secondary" disabled>Print Receipt</button>
                  <button class="btn btn-primary">Save Payment</button>"""
    new_buttons = """                  <button class="btn btn-secondary" disabled>Print Receipt</button>
                  <button class="btn btn-primary" onclick="saveFee()">Save Payment</button>"""
    content = content.replace(old_buttons, new_buttons)
    
    # Update Student summary IDs for JS
    old_summary = """            <div class="student-summary">
              <div class="avatar"></div>
              <div>
                <div style="font-weight: 700; font-size: var(--text-lg)">Ahmed Khan</div>
                <div style="color: var(--gray-600); font-size: var(--text-sm)">Class: 8-A | Adm No: ADM-0042</div>
              </div>
              <div class="due-amount">
                <span>Total Overdue</span>
                Rs 4,500
              </div>
            </div>"""
            
    new_summary = """            <div class="student-summary">
              <div class="avatar"></div>
              <div>
                <div id="sumName" style="font-weight: 700; font-size: var(--text-lg)">Select a Student</div>
                <div id="sumDetails" style="color: var(--gray-600); font-size: var(--text-sm)">Class: - | Adm No: -</div>
              </div>
              <div class="due-amount">
                <span>Total Overdue</span>
                <span id="sumOverdue">Rs 0</span>
              </div>
            </div>"""
    content = content.replace(old_summary, new_summary)
    
    # Inject JS at the bottom
    js_code = """
<script>
let currentStudentId = null;

async function loadStudents() {
    try {
        const data = await API.get('/students/');
        const select = document.getElementById('studentSelect');
        select.innerHTML = '<option value="">-- Select Student --</option>';
        data.items.forEach(s => {
            let opt = document.createElement('option');
            opt.value = s.id;
            opt.dataset.name = s.first_name + ' ' + s.last_name;
            opt.dataset.adm = s.admission_no;
            opt.dataset.cls = s.class_id || '?';
            opt.textContent = `${s.first_name} ${s.last_name} (${s.admission_no})`;
            select.appendChild(opt);
        });
    } catch(e) {
        console.error(e);
        Toast.show('Error loading students', 'danger');
    }
}

async function loadStudentData() {
    const select = document.getElementById('studentSelect');
    const option = select.options[select.selectedIndex];
    if(!option.value) {
        currentStudentId = null;
        document.getElementById('sumName').innerText = 'Select a Student';
        document.getElementById('sumDetails').innerText = 'Class: - | Adm No: -';
        document.getElementById('historyTable').innerHTML = '<tr><td colspan="4">Select a student...</td></tr>';
        return;
    }
    
    currentStudentId = option.value;
    document.getElementById('sumName').innerText = option.dataset.name;
    document.getElementById('sumDetails').innerText = `Class: ${option.dataset.cls} | Adm No: ${option.dataset.adm}`;
    
    // Load history
    try {
        const fees = await API.get(`/fees/student/${currentStudentId}`);
        const tbody = document.getElementById('historyTable');
        tbody.innerHTML = '';
        let totalOverdue = 0;
        
        if(fees.items.length === 0) {
            tbody.innerHTML = '<tr><td colspan="4">No transactions found</td></tr>';
        } else {
            fees.items.forEach(f => {
                if(f.status !== 'paid') totalOverdue += (f.amount_due - f.amount_paid);
                let badgeClass = f.status === 'paid' ? 'badge-paid' : 'badge-pending';
                tbody.innerHTML += `<tr>
                    <td>${f.due_date}</td>
                    <td>${f.fee_type}</td>
                    <td>Rs ${f.amount_due}</td>
                    <td><span class="badge ${badgeClass}">${f.status}</span></td>
                </tr>`;
            });
        }
        document.getElementById('sumOverdue').innerText = `Rs ${totalOverdue}`;
    } catch(e) {
        console.error(e);
        Toast.show('Error loading fee history', 'danger');
    }
}

async function saveFee() {
    if(!currentStudentId) {
        Toast.show('Please select a student first', 'warning');
        return;
    }
    
    const payload = {
        student_id: currentStudentId,
        fee_type: document.getElementById('feeType').value,
        amount_due: parseFloat(document.getElementById('amountDue').value),
        amount_paid: parseFloat(document.getElementById('amountPaid').value),
        due_date: document.getElementById('dueDate').value,
        payment_method: document.getElementById('paymentMethod').value,
        notes: document.getElementById('notes').value,
        status: (parseFloat(document.getElementById('amountPaid').value) >= parseFloat(document.getElementById('amountDue').value)) ? 'paid' : 'unpaid'
    };
    
    try {
        const res = await API.post('/fees/', payload);
        Toast.show('Fee record saved successfully!');
        document.getElementById('receiptNo').value = res.receipt_no || 'Saved';
        loadStudentData(); // refresh history
    } catch(e) {
        console.error(e);
        Toast.show(e.message || 'Error saving fee', 'danger');
    }
}

document.addEventListener('DOMContentLoaded', loadStudents);
</script>
</body>"""

    content = content.replace('</body>', js_code)
    
    with open('frontend/templates/fees.html', 'w', encoding='utf-8') as f:
        f.write(content)

fix_fees()
print("Fees frontend dynamic logic injected OK!")
