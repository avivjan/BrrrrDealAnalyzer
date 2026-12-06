<script setup lang="ts">
/**
 * Propose a change. Step 1 "Check the figures" asks the server for the before →
 * after preview (nothing is saved); step 2 opens its Loan Change Record to sign,
 * and the other member must sign it too before anything changes. The default date is today on this
 * device; a change may fall on any day (D15) but not in the future.
 *
 * The four interest-free types also ask whose loan it is (Aviv's or Yarden's). Each is its own
 * balance with no interest, separate from the 1% loan (tasks/todo/MemberLoanInterestFreeLoans.md).
 */
import { computed, reactive, ref, watch } from "vue";

import { memberLoanApi } from "../../api/memberLoan";
import type { MemberLoanEventType, MemberLoanMemberRole, MemberLoanPreview, MemberLoanProposalCreate } from "../../types/memberLoan";
import { deviceToday, formatLoanMoney, memberLoanErrorMessage } from "../../utils/memberLoanText";
import LoanAmountInput from "./LoanAmountInput.vue";
import MemberLoanBucketsTable from "./MemberLoanBucketsTable.vue";

const props = defineProps<{ lenderName: string; yardenName: string; otherMemberName: string; busy?: boolean }>();
const emit = defineEmits<{ submit: [body: MemberLoanProposalCreate] }>();

const EVENT_TYPE_CHOICES = computed<{ value: MemberLoanEventType; label: string; help: string }[]>(() => [
  {
    value: "lender_withdrawal",
    label: `${props.lenderName} withdraws money`,
    help: "Use the day the money left the company account. It is taken from interest first, then principal.",
  },
  {
    value: "lender_additional_advance",
    label: `${props.lenderName} lends more`,
    help: "Added to principal from that day. Needs the written agreement both members signed.",
  },
  {
    value: "yarden_capital_contribution_reduction",
    label: `${props.yardenName} puts in capital`,
    help: `Reduces the debt from that day and is credited to ${props.lenderName}'s capital account.`,
  },
  {
    value: "yarden_additional_withdrawal_increase",
    label: `${props.yardenName} withdraws money`,
    help: `Increases principal from that day and is debited from ${props.lenderName}'s capital account. It is covered by Section 7A of the Agreement (Amendment No. 1) and needs the written agreement both members signed.`,
  },
  {
    value: "interest_payment_election",
    label: "Interest choice for a month",
    help: "On the 1st, the month's interest is either added to the debt (the default) or paid in cash.",
  },
]);
const INTEREST_FREE_HELP =
  "Interest-free (0%), and separate from the 1% loan: it never changes the Amount Owed. The signed record is the loan agreement. ";
const INTEREST_FREE_CHOICES = computed<{ value: MemberLoanEventType; label: string; help: string }[]>(() => [
  {
    value: "interest_free_loan_to_company",
    label: "A member lends the company money",
    help: INTEREST_FREE_HELP + "The company may repay it at any time, and within 30 days if the member asks in writing.",
  },
  {
    value: "interest_free_repayment_by_company",
    label: "The company repays a member's loan",
    help: INTEREST_FREE_HELP + "It reduces what the company still owes that member, never below zero.",
  },
  {
    value: "interest_free_loan_to_member",
    label: "The company lends a member money",
    help: INTEREST_FREE_HELP + "The member may repay it at any time, and within 30 days if the company asks in writing.",
  },
  {
    value: "interest_free_repayment_by_member",
    label: "A member repays the company's loan",
    help: INTEREST_FREE_HELP + "It reduces what that member still owes the company, never below zero.",
  },
]);

const form = reactive({
  event_type: "lender_withdrawal" as MemberLoanEventType,
  effective_date: deviceToday(),
  amount: null as string | null,
  interest_election_choice: "cash" as "reinvest" | "cash",
  interest_free_loan_member: "lender" as MemberLoanMemberRole,
  written_agreement_date: "",
  written_agreement_description: "",
  payment_reference: "",
  note: "",
});
const preview = ref<MemberLoanPreview | null>(null);
const previewError = ref<string | null>(null);
const checking = ref(false);

const needsAmount = computed(() => form.event_type !== "interest_payment_election");
const isInterestFree = computed(() => form.event_type.startsWith("interest_free_"));
const needsWrittenAgreement = computed(
  () => form.event_type === "lender_additional_advance" || form.event_type === "yarden_additional_withdrawal_increase",
);
const helpText = computed(
  () => [...EVENT_TYPE_CHOICES.value, ...INTEREST_FREE_CHOICES.value].find((c) => c.value === form.event_type)?.help ?? "",
);
const latestAllowedDate = computed(() => {
  const [year, month, day] = deviceToday().split("-").map((p) => Number.parseInt(p, 10));
  const tomorrow = new Date(Date.UTC(year!, month! - 1, day! + 1));
  return tomorrow.toISOString().slice(0, 10);
});
const formComplete = computed(
  () =>
    Boolean(form.effective_date) &&
    (!needsAmount.value || Boolean(form.amount)) &&
    (!needsWrittenAgreement.value || (Boolean(form.written_agreement_date) && form.written_agreement_description.trim().length > 0)),
);

watch(form, () => {
  preview.value = null;
  previewError.value = null;
});

function body(): MemberLoanProposalCreate {
  return {
    event_type: form.event_type,
    effective_date: form.effective_date,
    amount: needsAmount.value ? form.amount : null,
    interest_election_choice: form.event_type === "interest_payment_election" ? form.interest_election_choice : null,
    interest_free_loan_member: isInterestFree.value ? form.interest_free_loan_member : null,
    written_agreement_date: needsWrittenAgreement.value ? form.written_agreement_date : null,
    written_agreement_description: needsWrittenAgreement.value ? form.written_agreement_description.trim() : null,
    payment_reference: form.payment_reference.trim() || null,
    note: form.note.trim() || null,
  };
}

async function checkFigures() {
  checking.value = true;
  previewError.value = null;
  try {
    preview.value = await memberLoanApi.preview(body());
  } catch (error) {
    previewError.value = memberLoanErrorMessage(error);
  } finally {
    checking.value = false;
  }
}

function send() {
  emit("submit", body());
}
</script>

<template>
  <form class="flex flex-col gap-4" data-testid="member-loan.propose-form" @submit.prevent="preview ? send() : checkFigures()">
    <fieldset class="flex flex-col gap-2">
      <legend class="mb-1 text-sm font-medium text-fg">What happened?</legend>
      <label
        v-for="choice in EVENT_TYPE_CHOICES"
        :key="choice.value"
        class="flex cursor-pointer items-center gap-2 rounded-ctl border border-line px-3 py-2 text-sm text-fg"
        :class="form.event_type === choice.value && 'border-primary bg-primary/5'"
      >
        <input v-model="form.event_type" type="radio" name="member-loan-event-type" :value="choice.value" :data-testid="`member-loan.type-${choice.value}`" />
        {{ choice.label }}
      </label>
      <p class="mt-2 text-xs font-medium uppercase tracking-wide text-fg-muted">Interest-free loans (0%, separate from this loan)</p>
      <label
        v-for="choice in INTEREST_FREE_CHOICES"
        :key="choice.value"
        class="flex cursor-pointer items-center gap-2 rounded-ctl border border-line px-3 py-2 text-sm text-fg"
        :class="form.event_type === choice.value && 'border-primary bg-primary/5'"
      >
        <input v-model="form.event_type" type="radio" name="member-loan-event-type" :value="choice.value" :data-testid="`member-loan.type-${choice.value}`" />
        {{ choice.label }}
      </label>
      <p class="text-xs text-fg-muted" data-testid="member-loan.type-help">{{ helpText }}</p>
    </fieldset>

    <fieldset v-if="isInterestFree" class="flex flex-col gap-1" data-testid="member-loan.interest-free-member">
      <legend class="mb-1 text-sm font-medium text-fg">Whose loan?</legend>
      <div class="flex flex-wrap gap-3">
        <label class="flex items-center gap-2 text-sm text-fg">
          <input v-model="form.interest_free_loan_member" type="radio" value="lender" data-testid="member-loan.interest-free-member-lender" /> {{ lenderName }}
        </label>
        <label class="flex items-center gap-2 text-sm text-fg">
          <input v-model="form.interest_free_loan_member" type="radio" value="yarden" data-testid="member-loan.interest-free-member-yarden" /> {{ yardenName }}
        </label>
      </div>
    </fieldset>

    <div class="grid gap-4 sm:grid-cols-2">
      <div class="flex flex-col gap-1">
        <label for="member-loan-date" class="text-sm font-medium text-fg">
          {{ form.event_type === "interest_payment_election" ? "Interest Date (the 1st)" : "Date the money moved" }}
        </label>
        <input
          id="member-loan-date"
          v-model="form.effective_date"
          type="date"
          :max="latestAllowedDate"
          required
          class="rounded-ctl border border-line bg-page px-3 py-2 text-fg"
          data-testid="member-loan.date-input"
        />
      </div>
      <LoanAmountInput v-if="needsAmount" id="member-loan-amount" v-model="form.amount" label="Amount" />
      <fieldset v-else class="flex flex-col gap-1">
        <legend class="text-sm font-medium text-fg">The month's interest is</legend>
        <label class="flex items-center gap-2 text-sm text-fg"><input v-model="form.interest_election_choice" type="radio" value="cash" /> paid to {{ lenderName }} in cash</label>
        <label class="flex items-center gap-2 text-sm text-fg"><input v-model="form.interest_election_choice" type="radio" value="reinvest" /> added to the debt</label>
      </fieldset>
    </div>

    <div v-if="needsWrittenAgreement" class="grid gap-4 rounded-ctl border border-warning/50 bg-warning/5 p-3 sm:grid-cols-[12rem,1fr]" data-testid="member-loan.written-agreement">
      <p class="text-sm text-fg sm:col-span-2">This change needs the written agreement both members signed.</p>
      <div class="flex flex-col gap-1">
        <label for="member-loan-agreement-date" class="text-sm font-medium text-fg">Agreement date</label>
        <input id="member-loan-agreement-date" v-model="form.written_agreement_date" type="date" required class="rounded-ctl border border-line bg-page px-3 py-2 text-fg" />
      </div>
      <div class="flex flex-col gap-1">
        <label for="member-loan-agreement-description" class="text-sm font-medium text-fg">Short description</label>
        <input id="member-loan-agreement-description" v-model="form.written_agreement_description" maxlength="500" required class="rounded-ctl border border-line bg-page px-3 py-2 text-fg" placeholder="For example: side letter signed by both" />
      </div>
    </div>

    <div class="grid gap-4 sm:grid-cols-2">
      <div class="flex flex-col gap-1">
        <label for="member-loan-reference" class="text-sm font-medium text-fg">Payment reference <span class="font-normal text-fg-muted">(optional)</span></label>
        <input id="member-loan-reference" v-model="form.payment_reference" maxlength="200" class="rounded-ctl border border-line bg-page px-3 py-2 text-fg" placeholder="For example a Mercury transaction id" />
      </div>
      <div class="flex flex-col gap-1">
        <label for="member-loan-note" class="text-sm font-medium text-fg">Note <span class="font-normal text-fg-muted">(optional)</span></label>
        <input id="member-loan-note" v-model="form.note" maxlength="1000" class="rounded-ctl border border-line bg-page px-3 py-2 text-fg" />
      </div>
    </div>

    <p v-if="previewError" class="rounded-ctl border border-negative/40 bg-negative/10 p-3 text-sm text-fg" role="alert" data-testid="member-loan.preview-error">{{ previewError }}</p>

    <div v-if="preview" class="flex flex-col gap-2 rounded-ctl border border-line bg-surface-muted p-3" data-testid="member-loan.preview">
      <p class="text-sm text-fg">
        If {{ otherMemberName }} signs it too<template v-if="form.amount && needsAmount"> this {{ formatLoanMoney(form.amount) }} change</template>, on that day:
      </p>
      <p v-if="preview.interest_free_direction" class="text-sm font-semibold tabular-nums text-fg" data-testid="member-loan.preview-interest-free">
        Interest-free loan balance: {{ formatLoanMoney(preview.interest_free_balance_before) }} → {{ formatLoanMoney(preview.interest_free_balance_after) }}
      </p>
      <MemberLoanBucketsTable v-else :before="preview.buckets_before" :after="preview.buckets_after" />
    </div>

    <div class="flex flex-wrap items-center gap-3">
      <UiButton v-if="!preview" type="submit" variant="secondary" :loading="checking" :disabled="!formComplete || checking" data-testid="member-loan.check">
        Check the figures
      </UiButton>
      <UiButton v-else type="submit" variant="primary" :loading="busy" :disabled="busy" data-testid="member-loan.send">
        <i class="pi pi-pen-to-square" aria-hidden="true" /> Review and sign
      </UiButton>
      <span class="text-xs text-fg-muted">You sign its Loan Change Record first; nothing changes until {{ otherMemberName }} signs it too.</span>
    </div>
  </form>
</template>
