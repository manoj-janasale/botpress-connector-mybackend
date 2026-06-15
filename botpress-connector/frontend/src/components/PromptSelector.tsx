type Props = {
  value: string;
  onChange: (value: string) => void;
};

export default function PromptSelector({
  value,
  onChange,
}: Props) {
  return (
    <textarea
      rows={4}
      style={{
        width: "100%",
        marginTop: "8px",
      }}
      value={value}
      onChange={(e) =>
        onChange(e.target.value)
      }
      placeholder="Enter attack prompt..."
    />
  );
}