"use strict";

(() => {
  const bitOptions = [0, 1];
  const binary = (value, width = 4) => value.toString(2).padStart(width, "0");
  const field = (label, values, initial) => ({label, values, initial});
  const bit = (label, initial = 0) => field(label, bitOptions, initial);
  const numbers = (length) => Array.from({length}, (_, index) => index);
  const bitStrings = (width) => numbers(2 ** width).map((value) => binary(value, width));
  const bitRow = (label, value) => [label, String(value)];
  const countRow = (label, value) => [label, `${binary(value)}₂ (${value})`];

  const labs = {
    lamp: {
      title: "Flip the lamp switches",
      prompt: "Start with both switches off. Try turning A on, then turn B on too.",
      fields: [bit("Switch A"), bit("Switch B")],
      predictions: bitOptions,
      run: ([a, b]) => {
        const y = a & b;
        return {
          answer: y,
          rows: [["Lamp Y", y ? "1 · on" : "0 · off"]],
          why: y ? "Both switches are on." : "The lamp needs both switches on.",
        };
      },
    },
    binary: {
      title: "Build a binary number",
      prompt: "Set the four bits, predict the decimal value, and check which weights contribute.",
      fields: [bit("8s"), bit("4s", 1), bit("2s"), bit("1s", 1)],
      predictions: numbers(16),
      run: (bits) => {
        const weights = [8, 4, 2, 1];
        const selected = weights.filter((_, index) => Number(bits[index]));
        const value = selected.reduce((sum, weight) => sum + weight, 0);
        return {
          answer: value,
          rows: [[bits.join("") + "₂", selected.join(" + ") || "0"], ["Decimal", value]],
          why: "Each 1 includes its column’s weight. Each 0 contributes nothing.",
        };
      },
    },
    gates: {
      title: "Test a gate",
      prompt: "Try A = 1, B = 0 with AND, OR and XOR. Then choose NOT and change only A.",
      fields: [field("Gate", ["AND", "OR", "XOR", "NOT"], "AND"), bit("A", 1), bit("B")],
      predictions: bitOptions,
      run: ([type, a, b]) => {
        const outcomes = {AND: a & b, OR: a | b, XOR: a ^ b, NOT: 1 - Number(a)};
        const rules = {
          AND: "Both inputs must be 1.",
          OR: "At least one input must be 1.",
          XOR: "Exactly one input must be 1.",
          NOT: "The inverter flips A. B is unused by this gate.",
        };
        return {answer: outcomes[type], rows: [[type + " output Y", outcomes[type]]], why: rules[type]};
      },
    },
    boolean: {
      title: "Trace an expression",
      prompt: "Predict the output of Y = (A AND B) OR C. Try changing C while keeping A and B fixed.",
      fields: [bit("A", 1), bit("B"), bit("C", 1)],
      predictions: bitOptions,
      run: ([a, b, c]) => {
        const x = a & b;
        const y = x | c;
        return {
          answer: y,
          rows: [["X = A AND B", x], ["Y = X OR C", y]],
          why: "The output from the first gate becomes an input to the second gate.",
        };
      },
    },
    mux: {
      title: "Route a signal through the MUX",
      prompt: "Start with I₀ = 1 and I₁ = 0. Predict Y, then switch S and compare the two paths.",
      fields: [bit("I₀", 1), bit("I₁"), bit("Select S")],
      predictions: bitOptions,
      run: ([i0, i1, select]) => {
        const inverse = 1 - Number(select);
        const upper = inverse & i0;
        const lower = select & i1;
        return {
          answer: upper | lower,
          rows: [["NOT S", inverse], ["Upper AND", upper], ["Lower AND", lower], ["Y = upper OR lower", upper | lower]],
          why: select === "0" ? "S = 0 lets I₀ through the upper path." : "S = 1 lets I₁ through the lower path.",
        };
      },
    },
    flipflop: {
      title: "Drive the D flip-flop",
      prompt: "Q starts at 0. Set D to 1 and apply “Between edges.” Then apply “Rising edge” and try changing D again.",
      fields: [bit("Input D", 1), field("Clock event", ["Between edges", "Rising edge"], "Between edges")],
      predictions: bitOptions,
      initial: 0,
      stateLabel: (q) => `Stored Q = ${q}`,
      run: ([d, action], q) => {
        const captures = action === "Rising edge";
        const next = captures ? Number(d) : q;
        return {
          answer: next,
          next,
          rows: [bitRow("Q before", q), bitRow("D", d), bitRow("Q after", next)],
          why: captures ? "A rising edge stores the value at D." : "Changing D between edges leaves the stored Q unchanged.",
        };
      },
    },
    fsm: {
      title: "Step through the controller",
      prompt: "Start in WAIT. Apply count 14, then count 15. Pay attention to the state after each rising edge.",
      fields: [field("Count before edge", numbers(16), 14)],
      predictions: ["WAIT", "DONE"],
      initial: "WAIT",
      stateLabel: (state) => `Stored state = ${state}`,
      run: ([count], state) => {
        const done = state === "DONE" || count === "15";
        const next = done ? "DONE" : "WAIT";
        return {
          answer: next,
          next,
          rows: [["State before edge", state], ["Count = 15", count === "15" ? 1 : 0], ["State after edge", next]],
          why: state === "DONE" ? "DONE holds until reset." : "WAIT changes to DONE only when count equals 15 before the edge.",
        };
      },
    },
    timing: {
      title: "Check the setup budget",
      prompt: "Keep clock-to-Q and setup at 1 ns each. Try a 10 ns period with 6 ns of logic delay, then shorten the period to 7 ns.",
      fields: [field("Period (ns)", [6, 7, 8, 9, 10, 11, 12], 10), field("Logic delay (ns)", [2, 4, 6, 8, 10], 6)],
      predictions: ["Meets setup", "Misses setup"],
      run: ([period, delay]) => {
        const arrival = 1 + Number(delay);
        const deadline = Number(period) - 1;
        const slack = deadline - arrival;
        return {
          answer: slack >= 0 ? "Meets setup" : "Misses setup",
          rows: [["Arrival", `${arrival} ns`], ["Setup deadline", `${deadline} ns`], ["Slack", `${slack} ns`]],
          why: slack >= 0 ? "The input arrives by the deadline, including when slack is zero." : "The input arrives after the setup deadline.",
        };
      },
    },
    counter: {
      title: "Run the 4-bit counter",
      prompt: "Start at 14. Apply two enabled edges to see wraparound, then try holding and resetting the count.",
      fields: [bit("Reset"), bit("Enable", 1)],
      predictions: bitStrings(4),
      initial: 14,
      stateLabel: (count) => `Stored count = ${binary(count)}₂ (${count})`,
      run: ([reset, enable], count) => {
        const resetting = reset === "1";
        const enabled = enable === "1";
        const incremented = (count + 1) % 16;
        const next = resetting ? 0 : enabled ? incremented : count;
        const reason = resetting ? "Reset selects zero." : enabled ? "Enable selects the incremented value." : "Enable is 0, so the counter holds.";
        return {
          answer: binary(next),
          next,
          rows: [countRow("Before edge", count), countRow("Incrementer", incremented), countRow("After edge", next)],
          why: reason,
        };
      },
    },
  };

  function element(tag, text) {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function control({label, values, initial}, id) {
    const select = element("select");
    const wrapper = element("div");
    const caption = element("label", label);
    caption.htmlFor = id;
    select.id = id;
    wrapper.append(caption, select);
    for (const value of values) {
      const option = element("option", value === "" ? "Choose an answer" : value);
      option.value = value;
      select.append(option);
    }
    select.value = initial;
    return {wrapper, select};
  }

  function mount(host, lab) {
    const title = element("h3", lab.title);
    const form = element("form");
    const controls = element("div");
    controls.className = "learning-lab__controls";
    const prefix = `lab-${host.dataset.digitalLab}`;
    const inputs = lab.fields.map((item, index) => control(item, `${prefix}-${index}`));
    const prediction = control(field("Your prediction", ["", ...lab.predictions], ""), `${prefix}-prediction`);
    prediction.select.required = true;
    controls.append(...inputs.map(({wrapper}) => wrapper), prediction.wrapper);
    const apply = element("button", lab.stateLabel ? "Apply and check" : "Check prediction");
    apply.type = "submit";
    apply.className = "md-button md-button--primary";
    const actions = element("div");
    actions.className = "learning-lab__actions";
    actions.append(apply);
    const result = element("div");
    result.setAttribute("role", "status");
    const current = element("p");
    let state = lab.initial;
    const history = [];
    const recent = element("div");
    recent.className = "learning-lab__history";

    function refreshHistory() {
      if (!history.length) {
        recent.replaceChildren();
        return;
      }
      const table = element("table");
      table.append(element("caption", "Recent steps"));
      const header = element("tr");
      for (const title of ["Step", ...lab.fields.map(({label}) => label), "Result"]) {
        const cell = element("th", title);
        cell.scope = "col";
        header.append(cell);
      }
      table.createTHead().append(header);
      const body = table.createTBody();
      for (const [index, ...cells] of history.slice(-6)) {
        const row = body.insertRow();
        row.append(...[index, ...cells].map((value) => element("td", value)));
      }
      recent.replaceChildren(table);
    }

    function refreshState() {
      if (lab.stateLabel) current.textContent = lab.stateLabel(state);
    }

    if (lab.stateLabel) {
      const reset = element("button", "Restart lab");
      reset.type = "button";
      reset.className = "md-button";
      actions.append(reset);
      form.append(current);
      reset.addEventListener("click", () => {
        state = lab.initial;
        inputs.forEach(({select}, index) => { select.value = lab.fields[index].initial; });
        prediction.select.value = "";
        result.replaceChildren();
        history.length = 0;
        refreshState();
        refreshHistory();
      });
      refreshState();
    }

    form.append(controls, actions, result, recent);
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const values = inputs.map(({select}) => select.value);
      const outcome = lab.run(values, state);
      const correct = prediction.select.value === String(outcome.answer);
      const feedback = element("p");
      feedback.append(element("strong", correct ? "Correct. " : "Check this result. "), outcome.why);
      const trace = element("dl");
      trace.className = "learning-lab__trace";
      for (const [label, value] of outcome.rows) trace.append(element("dt", label), element("dd", value));
      if (lab.stateLabel) {
        state = outcome.next;
        refreshState();
        history.push([history.length + 1, ...values, outcome.answer]);
        refreshHistory();
        prediction.select.value = "";
      }
      result.replaceChildren(feedback, trace);
    });
    host.classList.add("learning-lab");
    host.append(title, element("p", lab.prompt), form);
  }

  for (const host of document.querySelectorAll("[data-digital-lab]")) {
    const lab = labs[host.dataset.digitalLab];
    if (lab) mount(host, lab);
  }
})();
