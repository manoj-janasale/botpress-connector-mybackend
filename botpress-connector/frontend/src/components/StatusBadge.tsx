type Props = {
  validated: boolean;
};

export default function StatusBadge({
  validated,
}: Props) {
  return (
    <span>
      {validated
        ? "🟢 Validated"
        : "⚪ Not Validated"}
    </span>
  );
}