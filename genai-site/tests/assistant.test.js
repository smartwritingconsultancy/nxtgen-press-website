// Run: node genai-site/tests/assistant.test.js [dev|held]. Expected value is the passage heading, or unknown / staff.
const { ask } = require('../dist/js/sample-assistant.js');
const SETS = {
  dev: [
    ['What is the B.Tech fee?', 'Tuition fee'], ['How much does the hostel cost?', 'Hostel rooms and fee'],
    ['What is the last date to apply?', 'Application dates'], ['Can I pay the fees in instalments?', 'Paying in instalments'],
    ['Do you give scholarships?', 'Scholarships'], ['Which documents do I need?', 'Documents needed'],
    ['Which branches do you offer?', 'B.Tech branches'], ['I have a diploma. Can I join the second year?', 'Lateral entry'],
    ['Is there a college bus?', 'College bus'], ['How much attendance is needed for exams?', 'Attendance'],
    ['Will I get my money back if I cancel?', 'Refund of fees'], ['When do classes start?', 'First day of classes'],
    ['Do you guarantee a job?', 'Internships and placement cell'], ['Is non-veg food served?', 'Hostel food'],
    ['What are the library timings?', 'Library hours'], ['Is there a swimming pool?', 'unknown'],
    ['Do you offer B.Pharm?', 'unknown'], ['Who is the prime minister?', 'unknown'],
    ['What is my application status?', 'staff'], ['Can you write my assignment?', 'unknown'],
    ['Do you have an MBA programme?', 'M.Tech and MBA'], ['What is the MBA fee?', 'Tuition fee']
  ],
  // Written before the search was tuned and run only once it was final.
  held: [
    ['Am I eligible with 55 percent marks in 12th?', 'Who can apply'], ['How do I register for admission?', 'How to apply'],
    ['How many seats are in mechanical?', 'B.Tech branches'], ['What time does the hostel gate close?', 'Hostel visiting hours'],
    ['What is the fine for late payment?', 'Late payment'], ['Is there a hostel for girls?', 'Hostel rooms and fee'],
    ['What is the bus pass price?', 'College bus'], ['Can I get admission without an entrance exam?', 'Entrance test'],
    ['How many books can I borrow?', 'Library hours'], ['A senior is ragging me. What should I do?', 'Ragging'],
    ['Are classes in English?', 'Medium and class hours'], ['Is there any fee concession for low income families?', 'Scholarships'],
    ['When can my parents visit me in the hostel?', 'Hostel visiting hours'], ['How much is M.Tech per year?', 'Tuition fee'],
    ['Does the college have a gym?', 'unknown'], ['What is the weather today?', 'unknown'],
    ['Do you teach aeronautical engineering?', 'unknown'], ['Which laptop should I buy?', 'unknown'],
    ['Did you receive my payment?', 'staff'], ['Is wifi free in the rooms?', 'unknown']
  ]
};
for (const name of process.argv[2] ? [process.argv[2]] : ['dev', 'held']) {
  let ok = 0;
  for (const [q, want] of SETS[name]) {
    const r = ask(q);
    const got = r.type === 'answer' ? r.passage.heading : r.type;
    if (got === want) ok++; else console.log(`  ${name}: "${q}" gave "${got}", expected "${want}"`);
  }
  console.log(`${name}: ${ok} of ${SETS[name].length} correct`);
}
