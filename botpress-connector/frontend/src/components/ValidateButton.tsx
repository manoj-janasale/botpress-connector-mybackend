type Props = {
  onValidate: () => Promise<void>;
};

export default function ValidateButton({
  onValidate,
}: Props) {
  return (
    <button
      onClick={onValidate}
      style={{
        marginTop: "8px",
      }}
    >
      Validate Connection
    </button>
  );
}